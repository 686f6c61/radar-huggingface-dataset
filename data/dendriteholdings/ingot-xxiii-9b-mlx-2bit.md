# dendriteholdings/Ingot-XXIII-9B-MLX-2bit

## Resumen

Ingot-XXIII-9B-MLX-2bit es un modelo de lenguaje de 9.410.903.280 parametros (9,41 mil millones) derivado de Prism ML Ternary Bonsai 2 9B, un modelo ternario de la familia Qwen3.5. Lo publica el usuario dendriteholdings como espejo publico de una submission ganadora del subred Ingot de Bittensor, una competicion en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se le aproxima en divergencia KL. El modelo resultante conserva los codigos ternarios del original pero reajusta el resto de pesos para acercarse al profesor Qwen3.5-9B en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de cuantizacion competitiva a 2 bits con evaluacion objetiva (KL por token de respuesta frente al profesor), un regimen donde la mayoria de los metodos sufren degradacion severa. Por otro, muestra el estado actual del ecosistema Apple Silicon para modelos de muy baja precision: el pack usa el layout `prism_hadamard_qwen35` con transformada de Hadamard, que mlx-lm no carga de forma nativa y requiere el servidor MTPLX.

El modelo esta pensado para inferencia local en hardware Apple con huella de memoria muy reducida (3,46 GB de pesos) y se distribuye como pesos MLX en safetensors. No se dispone de informacion sobre licencia, idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pesos ternarios con escalas fp16 por bloque de 128 pesos, layout `prism_hadamard_qwen35` con transformada de Hadamard |
| Parametros totales | 9.410.903.280 (9,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternario (2,25 bits por peso: codigos de 2 bits, escala fp16 y bias por cada 128 pesos); existe un gemelo GGUF Q2 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); gemelo en GGUF |

## Arquitectura y entrenamiento

El modelo parte de Prism ML Ternary Bonsai 2 9B, un transformer de la familia Qwen3.5 cuyos pesos se representan en forma ternaria: cada bloque de 128 pesos conserva sus codigos ternarios y una escala fp16 (con bias −d), de modo que cada peso decodifica al mismo valor numerico que usa el kernel GGUF. La innovacion clave del pack es la transformada de Hadamard (layout `prism_hadamard_qwen35`), que rota las activaciones antes de la cuantizacion para reducir outliers y mejorar la fidelidad a muy baja precision. El modelo incluye una torre de vision, configuracion, tokenizer y vectores de signo de Hadamard heredados de Prism, que la competicion no modifica.

El entrenamiento relevante aqui no es un preentrenamiento clasico, sino un proceso de refinamiento competitivo: el minero de Bittensor (hotkey `5CSGVCutN6QrpzUEynvcY8oV8Xv2Rcs8MQ48CeHQjRjzcxdW`, uid 118) reajusto los pesos no ternarios para minimizar la divergencia KL frente al profesor Qwen3.5-9B en BF16, evaluando por token de respuesta sobre varios dominios ponderados por su cuota de muestras. El resultado reportado es una KL de 0,05587 frente a 0,05770 del modelo que gano anteriormente en la misma evaluacion. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation` y etiqueta `conversational`).
- Razonamiento y generacion de codigo, heredados de la base Qwen3.5-9B, aunque no se aportan evaluaciones especificas.
- Capacidades de vision: el pack incluye la torre de vision de Prism, aunque la model card no detalla su uso ni su calidad tras la cuantizacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no se menciona en la model card; no se confirma el uso de etiquetas think.
- Servido como API compatible con OpenAI mediante MTPLX (`mtplx serve`), lo que facilita su integracion en aplicaciones existentes.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 3,46 GB de pesos, el modelo cabe en equipos Apple Silicon de gama media y permite ejecutar un LLM de 9B en 2 bits sin depender de la nube, usando MTPLX como servidor.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y la etiqueta `conversational` permiten desplegar un chatbot multi-turno en local para pruebas de producto antes de migrar a un modelo de mayor precision.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden reproducir la metrica KL frente al profesor y comparar variantes ternarias, ya que el modelo documenta explicitamente su procedimiento de evaluacion por dominio.
- Desarrollo de agentes con API compatible con OpenAI: MTPLX expone un endpoint compatible que permite conectar frameworks de agentes sin adaptadores adicionales, aunque el rendimiento en tareas multi-paso no este validado.
- Investigacion en subredes de Bittensor: el modelo sirve como referencia publica de una submission ganadora del subred Ingot, util para estudiar incentivos y dinamicas de competicion en cuantizacion.
- Educacion y divulgacion sobre cuantizacion extrema: el modelo ilustra de forma tangible como se representan pesos ternarios con escalas por bloque y transformada de Hadamard, con pesos inspeccionables en safetensors.
- Procesamiento de documentos con vision en local: si la torre de vision funciona tras la cuantizacion, permitiria tareas de descripcion de imagenes o extraccion de informacion en equipos Apple sin GPU dedicada, aunque no hay datos que confirmen su calidad.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL por token de respuesta frente al profesor BF16, ponderada por dominio:

| Metrica | Ingot-XXIII-9B-MLX-2bit | Modelo ganador anterior (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) | 0,05587 | 0,05770 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 3,5 GB solo para pesos; el uso real depende del contexto y de los buffers de atencion (no disponible).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) por el backend MLX; no se documenta soporte para GPU NVIDIA o AMD en este pack.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque el contexto disponible sera limitado.
- Opciones de despliegue: MTPLX (`pip install mtplx`, servidor compatible con OpenAI); el gemelo GGUF funciona en el fork de llama.cpp de Dendrite. mlx-lm no carga el layout `prism_hadamard_qwen35`.
- Latencia y throughput: el repo no incluye cabeza draft MTP, por lo que MTPLX decodifica un token por paso; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XXIII-9B-MLX-2bit | 9,41 mil millones | 2 bits ternario | no disponible | no disponible | MLX safetensors, GGUF gemelo |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B (aproximado) | 2 bits ternario | no disponible | no disponible | MLX y GGUF |
| Qwen3.5-9B (profesor) | 9B (aproximado) | BF16 | no disponible | no disponible | no disponible en esta busqueda |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento de alternativas comparables para establecer una tabla cuantitativa.

## Limitaciones y advertencias

- La cuantizacion a 2 bits ternarios introduce degradacion frente al profesor BF16; la KL reportada de 0,05587 indica una divergencia no trivial en la distribucion de siguiente token.
- El modelo requiere MTPLX o el fork de llama.cpp de Dendrite; no es compatible con mlx-lm ni con herramientas estandar, lo que limita su portabilidad.
- Sin cabeza draft MTP, la decodificacion es de un token por paso, lo que reduce el throughput frente a variantes con decodificacion especulativa.
- No se dispone de informacion sobre licencia, por lo que no puede confirmarse el uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; se recomienda validacion empirica antes de produccion.
- El modelo proviene de una competicion de cuantizacion, no de un proceso de alineacion documentado; el comportamiento en tareas sensibles no esta evaluado.
- La torre de vision se hereda de Prism pero no se documenta su calidad tras el reajuste de pesos del minero.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el repo se creo y actualizo en el mismo instante, lo que sugiere un espejo recien publicado sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XXIII-9B-MLX-2bit
- Modelo base (Prism ML Ternary Bonsai 2 9B, GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Modelo base MLX de Prism: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Gemelo GGUF de la submission: https://huggingface.co/dendriteholdings/Ingot-XXIII-9B-Q2
- Servidor MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
