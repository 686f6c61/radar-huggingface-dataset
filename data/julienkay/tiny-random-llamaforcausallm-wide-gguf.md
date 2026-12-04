# julienkay/tiny-random-LlamaForCausalLM-Wide-GGUF

## Resumen

`julienkay/tiny-random-LlamaForCausalLM-Wide-GGUF` es un conjunto de ficheros GGUF derivados de un modelo `LlamaForCausalLM` de dos capas con pesos aleatorios y tamano oculto de 256, publicado por el desarrollador julienkay. No es un modelo entrenado ni destinado a producir texto util: su proposito es servir como fixture de pruebas para el paquete de Unity `tools.doji.transformers`, que implementa inferencia de transformers en C#.

El interes tecnico del repositorio no esta en sus capacidades linguisticas (genera texto aleatorio por construccion) sino en la cobertura de tipos de cuantizacion que ofrece: doce ficheros que abarcan desde IQ1_S e IQ1_M hasta MXFP4, TQ1_0 y TQ2_0, todos con matrices organizadas en bloques de 256 valores para que encajen con los tipos de peso con bloques de 256. Esto lo convierte en un banco de pruebas util para validar rutinas de dequantizacion y kernels de inferencia, no en un modelo de produccion.

Con 13.763.840 parametros totales y un repo de 0,1 GB, su huella es minima y puede ejecutarse en cualquier hardware. La licencia Apache 2.0 y el tokenizer de SmolLM2-135M-Instruct (tambien Apache 2.0) facilitan su redistribucion dentro de suites de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`), 2 capas, hidden size 256 |
| Parametros totales | 13.763.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_NL, IQ4_XS, MXFP4, TQ1_0, TQ2_0 (normas en F32 en todos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura declarada en el fichero: `llama`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con solo dos capas y dimension oculta de 256. No hay entrenamiento: los pesos son aleatorios. La particularidad de diseno es que cada fila de las matrices contiene bloques completos de 256 valores, lo que permite aplicar los tipos de cuantizacion con bloques de 256 valores del ecosistema GGUF sin desalineamientos.

El proceso de generacion de los ficheros esta documentado en la model card: primero se crea el modelo de transformers con `tools/causal_lm/make_models.py tiny --arch llama_wide --no-onnx`; despues se convierte con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) usando `--outtype f32`; y finalmente `make_models.py gguf-random --type <TIPO>` sustituye las matrices (embedding y pesos lineales) por bloques aleatorios del tipo indicado, ajustando la escala float16 de cada bloque a la desviacion tipica del tensor original en F32 (en MXFP4, la potencia de dos mas cercana como byte E8M0; en TQ2_0, valores 2-bit restringidos a 0, 1 y 2). Las normas y los metadatos permanecen intactos. Los pesos, por tanto, no son una cuantizacion del modelo de transformers, sino datos sinteticos para test. El tokenizer es el de `HuggingFaceTB/SmolLM2-135M-Instruct`.

## Capacidades

- Generacion de texto aleatorio: el modelo produce secuencias sin coherencia semantica, util solo como salida de referencia en tests.
- Cobertura de dequantizacion: permite validar la carga y dequantizacion de doce tipos de bloque GGUF distintos con gguf-py.
- Verificacion de logits y tokens de referencia: el repositorio incluye un paso `gguf-file-references` que escribe logits y tokens de referencia para comparar implementaciones.
- Integracion con Unity: pensado para el paquete `tools.doji.transformers` y su API `AutoModelForCausalLM.FromGguf` / `AutoTokenizer.FromGguf`.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el tokenizer es de SmolLM2, pero el modelo no genera lenguaje significativo).

## Casos de uso

- Test de kernels de dequantizacion: cargar cada uno de los doce ficheros y comparar los logits obtenidos con los de referencia generados por gguf-py para detectar desviaciones en la implementacion de bloques IQ, MXFP4 o TQ.
- Validacion de un motor de inferencia en C#/Unity: usar el modelo como caso minimo para comprobar que `AutoModelForCausalLM.FromGguf` y `AutoTokenizer.FromGguf` funcionan extremo a extremo antes de probar con modelos reales.
- Integracion continua en librerias GGUF: incluir los ficheros en la suite de tests de un parser o runtime para cubrir tipos exoticos (IQ1_M, TQ2_0, MXFP4) que rara vez aparecen en modelos publicos.
- Pruebas de memoria y alineamiento: al tener filas de exactamente 256 valores, sirve para verificar el manejo de bloques y el padding en kernels SIMD.
- Benchmark de carga: medir el tiempo de apertura y dequantizacion de cada variante en hardware modesto, dado el tamano reducido del repo (0,1 GB).
- Docencia y ejemplos: ilustrar en articulos o tutoriales la estructura interna de un GGUF y la diferencia entre tipos de cuantizacion sin necesidad de descargar modelos de decenas de GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo genera texto aleatorio, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquiera; no requiere aceleracion dedicada. Funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y en iGPU.
- Opciones de despliegue: llama.cpp, gguf-py para dequantizacion en Python, y el paquete Unity `tools.doji.transformers`. vLLM, TGI y Ollama no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles; al ser un modelo de 13,7 M de parametros, la latencia estara dominada por la sobrecarga de carga del fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| tiny-random-LlamaForCausalLM-Wide-GGUF | 13,7 M | no disponible | Fixture de test GGUF | Apache 2.0 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible en la informacion | Modelo instruct pequeno real | Apache 2.0 |
| Modelos "tiny-random" de transformers (p. ej. `hf-internal-testing/tiny-random-LlamaForCausalLM`) | ~10 M | no disponible | Tests de transformers en Python | Apache 2.0 |

La diferencia frente a los tiny-random habituales es la variedad de tipos de cuantizacion GGUF y el alineamiento a bloques de 256, orientado especificamente a probar runtimes GGUF.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no produce lenguaje coherente y no debe usarse en produccion ni en evaluaciones de calidad.
- No es una cuantizacion real del modelo de transformers; las matrices se sustituyen por bloques aleatorios, por lo que los logits no reflejan el comportamiento de un modelo entrenado.
- Sesgos conocidos: no aplica en la practica, al no haber datos de entrenamiento; el tokenizer de SmolLM2 puede introducir sesgos de vocabulario, pero irrelevantes aqui.
- Riesgo de alucinacion: total, en el sentido de que toda salida es ruido.
- Contexto e idiomas: no documentados; no asumir ninguna ventana de contexto concreta.
- Licencia Apache 2.0 permite uso comercial, pero el contenido carece de valor comercial mas alla de test.
- El tokenizer procede de SmolLM2-135M-Instruct (Apache 2.0); conviene mantener la atribucion si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/julienkay/tiny-random-LlamaForCausalLM-Wide-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizer de origen: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- llama.cpp (conversion GGUF): https://github.com/ggml-org/llama.cpp
