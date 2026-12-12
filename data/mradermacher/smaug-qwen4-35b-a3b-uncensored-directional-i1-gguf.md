# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4 y publicado por abacusai. Se trata de una edición de pesos (weight edit) que elimina la dirección de rechazo (refusal direction) del modelo original mediante técnicas de edición de representaciones sin reentrenamiento, dando como resultado una variante "abliterated" o sin censura. El repositorio que nos ocupa es una cuantización GGUF realizada por mradermacher, que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo combina capacidades de razonamiento, modo thinking, visión, tool calling y comportamiento agéntico, con una arquitectura MoE que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 56.376 millones según los tensores en safetensors. La ventana de contexto, los datos exactos de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

Su relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutar un modelo MoE de gran tamaño con activación reducida en GPUs de consumo gracias a las cuantizaciones i1 (imatrix) que van desde 20,8 GB hasta más de 35 GB; por otro, la eliminación de la censura permite investigar el comportamiento del modelo sin restricciones de rechazo, algo útil en entornos de investigación y en aplicaciones donde las negativas del modelo resultan problemáticas. La licencia Apache 2.0 facilita su uso comercial, aunque con las advertencias que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4, con soporte de visión (mmproj) y modo thinking |
| Parametros totales | 56.376.690.560 (56,38 B) |
| Parametros activos | aproximadamente 3 B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-IQ4_NL, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ3_S y otras variantes i1 con imatrix |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); los pesos originales en safetensors están en el modelo base |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts de la familia Qwen4 con 56,38 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Incorpora módulos de visión (etiqueta vision y mención a mmproj en la model card), modo de razonamiento thinking, soporte para uso agéntico y una innovación etiquetada como MTP (multi-token prediction, presumiblemente), aunque los detalles técnicos de dicha innovación no están disponibles en la información proporcionada.

El aspecto diferencial es la edición de pesos: el modelo ha sido sometido a una técnica de eliminación de la dirección de rechazo (refusal direction removal) mediante edición de representaciones sin reentrenamiento (training-free representation engineering). Esto implica identificar la dirección en el espacio de activaciones asociada a las respuestas de rechazo y sustraerla de los pesos, dando lugar a una variante "abliterated" o "uncensored". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Las cuantizaciones i1 emplean ficheros imatrix para preservar la calidad en tasas de bits bajas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento explícito con modo thinking (etiquetas think).
- Razonamiento matemático y resolución de problemas de múltiples pasos.
- Generación y comprensión de código, con soporte para uso agéntico.
- Capacidades de visión: procesamiento de imágenes mediante ficheros mmproj (disponibles en el repositorio estático).
- Tool calling y function calling para integración en pipelines y agentes.
- Comportamiento agéntico y razonamiento multi-paso orientado a tareas.
- Eliminación de la dirección de rechazo: el modelo no presenta el patrón habitual de negativas ante solicitudes que el modelo original rechazaría.
- Soporte multilingüe limitado al inglés según la model card.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo varía el comportamiento al eliminar la dirección de rechazo, comparando respuestas con el modelo base original en experimentos controlados.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_S (35,3 GB) o i1-IQ3_S (28,6 GB) permiten ejecutar un MoE de 56 B con activación de 3 B en GPUs como RTX 4090 (24 GB) mediante offloading parcial o en configuraciones multi-GPU.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y comportamiento agéntico permite integrarlo en flujos de revisión automática, generación de tests y corrección de errores, con la ventaja de que el modelo no rechaza solicitudes legítimas por falsos positivos de seguridad.
- Asistentes conversacionales sin restricciones de contenido: útil en entornos de ficción creativa, guiones o role-play donde las negativas del modelo resultan contraproducentes, siempre que se cumplan los requisitos legales y éticos del despliegue.
- Procesamiento de documentos con imágenes: gracias a los módulos de visión (mmproj), puede extraer información de capturas, diagramas o formularios escaneados y combinarla con razonamiento textual.
- Análisis de datos y razonamiento multi-paso: el modo thinking y la capacidad de razonamiento permiten abordar tareas de planificación, descomposición de problemas y verificación de resultados en entornos de investigación.
- Evaluación comparativa de cuantizaciones: el amplio abanico de cuantizaciones i1 (desde IQ1_S hasta Q6_K) permite medir el impacto de la compresión en la calidad de un MoE con activación reducida, un caso de estudio interesante para quienes investigan técnicas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 20,8 GB (i1-IQ1_S) y más de 40 GB (i1-Q6_K) para los pesos; a ello hay que sumar la memoria para el contexto KV, que depende de la longitud de contexto configurada (no disponible).
- Cuantizaciones recomendadas para calidad/velocidad: i1-Q4_K_S (35,3 GB) e i1-IQ4_XS (32,0 GB).
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones mayores con contexto largo; RTX 4090 (24 GB) solo para las cuantizaciones más pequeñas (IQ1_S a IQ2_M) o con offloading parcial a RAM.
- Configuraciones multi-GPU: dos RTX 4090 (48 GB) o una RTX 6000 Ada (48 GB) permiten ejecutar i1-Q4_K_S con margen para contexto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones IQ1/IQ2 y offloading parcial; en el resto de casos requiere múltiples GPUs o CPU+GPU híbrido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para los pesos originales en safetensors, vLLM o TGI (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un MoE con 3 B activos, se espera un throughput notablemente superior al de un modelo denso de 56 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional (i1-GGUF) | 56,38 B | ~3 B | no disponible | Apache 2.0 | GGUF | MoE con visión, thinking y sin censura |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B (aproximado) | ~3 B | no disponible | no disponible | GGUF | MoE abliterated de la generación anterior, sin visión confirmada |
| Qwen4-35B-A3B (base, no censurado) | 56,38 B | ~3 B | no disponible | Apache 2.0 | safetensors | Modelo original con dirección de rechazo intacta |

La comparativa se limita a los datos disponibles; no se dispone de cifras de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas dañinas, incorrectas o inapropiadas; no se han publicado evaluaciones de seguridad sobre esta variante.
- Riesgo elevado de alucinación, especialmente en cuantizaciones bajas (IQ1, IQ2) donde la compresión es agresiva.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La ventana de contexto no está documentada, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura conlleva riesgos legales y reputacionales; se recomienda revisar las políticas de contenido aplicables en cada jurisdicción.
- Las cuantizaciones i1-Q2_K_S y Q2_K están marcadas por el autor como de calidad muy baja; no se recomiendan para producción.
- El repositorio tiene 697,8 GB de tamaño total, lo que exige planificar el almacenamiento antes de descargar varias cuantizaciones.
- No hay información sobre el proceso de edición de pesos ni sobre posibles artefactos introducidos por la técnica de abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
