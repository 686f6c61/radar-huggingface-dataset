# mradermacher/Amoeba-2B-GGUF

## Resumen

Amoeba-2B-GGUF es la distribucion en formato GGUF del modelo Amoeba-2B, un modelo de lenguaje de tipo base desarrollado originalmente por el usuario leexamp y cuantizado por mradermacher. Con 2.516.756.480 parametros (aproximadamente 2,5 mil millones), se posiciona en la categoria de modelos pequenos orientados a tareas de decodificacion especulativa, segun las etiquetas declaradas por el autor. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo esta disenado exclusivamente para ingles y se distribuye en una amplia gama de cuantizaciones GGUF (desde Q2_K hasta f16), lo que facilita su despliegue en hardware de consumo. Su tamano compacto lo hace adecuado como modelo auxiliar en pipelines de decodificacion especulativa, donde un modelo pequeno propone tokens que un modelo mayor verifica, acelerando la generacion sin perdida de calidad.

La relevancia de esta ficha radica en que el repositorio original (leexamp/Amoeba-2B) no proporciona informacion detallada sobre arquitectura, datos de entrenamiento ni benchmarks; la model card de mradermacher se limita a documentar el proceso de cuantizacion. Por tanto, muchos parametros tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base leexamp/Amoeba-2B en la documentacion proporcionada. La libreria declarada es transformers y el tag "speculative-decoding" sugiere que el modelo esta pensado para actuar como draft model en esquemas de decodificacion especulativa, aunque no se confirma si su arquitectura incorpora mecanismos especificos para ello. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio cuantizado documenta exclusivamente el proceso de conversion a GGUF mediante herramientas de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen tanto cuantizaciones estaticas (este repositorio) como cuantizaciones ponderadas con imatrix en el repositorio hermano mradermacher/Amoeba-2B-i1-GGUF. No se documentan innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa nativa en la model card.

## Capacidades

- Generacion de texto en ingles: el modelo es de tipo base, por lo que genera continuaciones de texto sin un ajuste instructivo documentado.
- Decodificacion especulativa: segun el tag del autor, esta pensado para proponer tokens candidatos en pipelines de speculative decoding junto a un modelo mayor.
- Modelo pequeno: con 2,5 B de parametros, cabe en GPUs de consumo y puede ejecutarse en CPU con llama.cpp.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, vision o audio: no disponible (no documentado).

## Casos de uso

- Decodificacion especulativa en produccion: usar Amoeba-2B como draft model que propone secuencias de tokens rapidamente, verificadas por un modelo mayor, reduciendo la latencia de generacion en entornos de inferencia con vLLM o llama.cpp.
- Prototipado rapido en local: gracias a sus cuantizaciones Q4_K_S (1,6 GB) y Q4_K_M (1,7 GB), permite experimentar con generacion de texto en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Filtrado y clasificacion de texto a gran escala: su bajo coste computacional permite procesar grandes volumenes de documentos en ingles para tareas de preprocesamiento o etiquetado preliminar.
- Generacion de texto auxiliar en pipelines de datos: completar o expandir plantillas de texto en ingles dentro de procesos batch donde el throughput prima sobre la calidad maxima.
- Educacion e investigacion: servir como modelo de referencia para estudiar tecnicas de cuantizacion GGUF y comparar la degradacion de calidad entre tipos Q2_K, Q4_K_M y Q8_0.
- Pruebas de integracion con transformers: validar pipelines de carga de modelos GGUF y compatibilidad con endpoints en entornos de desarrollo antes de escalar a modelos mayores.
- Baseline en evaluaciones comparativas: emplear el modelo como linea base de 2,5 B en experimentos de investigacion sobre eficiencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y el repositorio base no aporta datos verificables en la documentacion consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K), 1,6-1,7 GB (Q4_K_S / Q4_K_M), 2,2 GB (Q6_K), 2,8 GB (Q8_0) y 5,1 GB (f16), incluyendo overhead minimo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) puede ejecutar las cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (segun compatibilidad), y transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Amoeba-2B-GGUF | ~2,5 B | no disponible | Apache 2.0 | GGUF | Orientado a speculative decoding; solo ingles |
| Qwen2.5-1.5B | 1,5 B | 32 K | Apache 2.0 | safetensors, GGUF | Multilingue, benchmarks publicados |
| Gemma-2-2B | 2,6 B | 8 K | Gemma license | safetensors, GGUF | Multilingue, benchmarks publicados |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | safetensors, GGUF | Ingles, benchmarks publicados |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento de Amoeba-2B para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay metricas publicadas que permitan evaluar su calidad frente a alternativas; se recomienda validacion propia antes de produccion.
- Modelo base sin ajuste instructivo documentado: no se garantiza un comportamiento alineado ni seguimiento de instrucciones.
- Solo ingles: el soporte multilingue no esta documentado y la etiqueta de idioma declara unicamente en.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en tareas factuales.
- Sesgos conocidos: no documentados por el autor; deben asumirse los sesgos tipicos de los corpus de entrenamiento en ingles.
- Contexto desconocido: al no especificarse la longitud de contexto, no se recomienda su uso en tareas que requieran ventanas largas sin verificacion previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la procedencia de los datos de entrenamiento del modelo base, no documentada.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Amoeba-2B-GGUF
- Modelo base: https://huggingface.co/leexamp/Amoeba-2B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Amoeba-2B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Amoeba-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
