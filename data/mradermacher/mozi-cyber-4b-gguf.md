# mradermacher/Mozi-Cyber-4b-GGUF

## Resumen

Mozi-Cyber-4b-GGUF es la version cuantizada en formato GGUF del modelo Mozi-Cyber-4b, publicada por el usuario mradermacher, especializado en generar cuantizaciones estaticas de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base, desarrollado por MoziLabs, esta orientado a tareas de seguridad informatica: auditoria de codigo, deteccion de vulnerabilidades y razonamiento aplicado a analisis de seguridad. La model card lo etiqueta como un modelo de tipo distillation, lo que sugiere que se ha entrenado a partir de las salidas de un modelo mayor, aunque no se detalla el profesor utilizado.

El dato mas llamativo es la discrepancia entre el nombre comercial ("4b", que sugiere 4 mil millones de parametros) y el recuento real de parametros en los pesos safetensors: 333.514.240, es decir, aproximadamente 333 millones. Esta cifra indica que, o bien el modelo base no tiene el tamano que su nombre sugiere, o bien el campo de parametros de Hugging Face corresponde a un subconjunto o a una version reducida. Cualquier evaluacion practica deberia verificar el tamano real de los pesos antes de asumir capacidades propias de un modelo de 4B.

La relevancia de esta ficha es doble: por un lado, documenta una opcion ligera y con licencia Apache 2.0 para tareas de analisis de seguridad; por otro, advierte de la escasez de informacion tecnica publicada (sin benchmarks, sin detalle de entrenamiento, sin contexto declarado), lo que limita su adopcion en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; probablemente decoder-only) |
| Parametros totales | 333.514.240 (segun safetensors); el nombre comercial indica "4b" |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags de Hugging Face indican `transformers`, `security`, `code-audit`, `vulnerability-detection`, `reasoning` y `distillation`, lo que apunta a un transformer decoder-only afinado para tareas de seguridad y razonamiento, probablemente mediante destilacion de un modelo profesor de mayor tamano. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La presencia de ficheros `mmproj` (multi-modal projection) en el repositorio GGUF sugiere que el modelo base incorpora algun componente multimodal, presumiblemente vision, aunque la model card no lo confirma ni describe su funcionamiento. Tampoco se documentan innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento extendido. El proceso de cuantizacion es el habitual de mradermacher: cuantizaciones estaticas sin imatrix (el propio autor indica que las versiones ponderadas no estan disponibles en el momento de publicacion).

## Capacidades

- Generacion de texto en ingles con enfasis en contenido tecnico de seguridad.
- Auditoria de codigo y deteccion de vulnerabilidades, segun los tags declarados por el autor.
- Razonamiento multi-paso orientado a analisis (tag `reasoning`).
- Capacidad multimodal inferida por la presencia de ficheros mmproj, aunque no documentada en la model card.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes: no disponible (no declarado).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo thinking explicito: no disponible (no se menciona en la model card).

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y senalar patrones conocidos de vulnerabilidad (inyeccion SQL, XSS, desbordamientos) antes del merge, aprovechando su afinado en `code-audit`.
- Triaje de hallazgos de SAST: usar el modelo para priorizar y explicar alertas generadas por herramientas estaticas, reduciendo el ruido que llega al equipo de seguridad.
- Formacion y concienciacion: generar explicaciones didacticas en ingles sobre clases de vulnerabilidad (CWE) y ejemplos de codigo vulnerable frente a codigo corregido.
- Asistente de analisis de dependencias: dado un listado de paquetes y versiones, pedirle contexto sobre riesgos conocidos y recomendaciones de actualizacion, siempre con verificacion humana.
- Generacion de pruebas de seguridad: redactar casos de prueba unitarios que ejerciten entradas maliciosas en funciones de validacion.
- Despliegue en entornos con recursos limitados: al tratarse de un GGUF de ~333M parametros, puede ejecutarse en CPU o en GPU de gama baja para tareas de clasificacion y resumen de informes de seguridad, sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~333M parametros, las cuantizaciones Q4_K_M ocupan del orden de 200-300 MB y las Q8_0 en torno a 350-400 MB; el f16 completo ronda los 670 MB. Los ficheros mmproj anaden 0,5-0,8 GB si se usa el componente multimodal.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4060). Para lotes grandes, una RTX 4090 o A100 aportarian throughput, no capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion estandar.
- Latencia y throughput: no disponibles; por tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozi-Cyber-4b (GGUF) | ~333M (segun safetensors) | no disponible | Seguridad y auditoria de codigo | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5B | 32K | Codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B | 1,5B | 32K | Codigo general | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B | 1,3B | 16K | Codigo general | DeepSeek License | Hugging Face |

La comparativa es orientativa: no hay benchmarks publicados de Mozi-Cyber-4b que permitan situarlo frente a alternativas de codigo de tamano similar. La ventaja diferencial declarada es su especializacion en seguridad, mientras que los modelos Qwen y DeepSeek ofrecen contextos documentados y ecosistemas mas maduros.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre indica "4b" pero los safetensors declaran ~333M parametros; verificar antes de asumir capacidades.
- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, deteccion de vulnerabilidades ni tareas de razonamiento.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Contexto desconocido: sin ventana declarada, no es apto para analisis de repositorios completos sin troceado previo.
- Riesgo de alucinacion: en tareas de seguridad, una falsa deteccion o un falso negativo pueden tener consecuencias graves; requiere validacion humana obligatoria.
- Sesgos: no documentados; al ser un modelo destilado y de nicho, puede heredar sesgos del profesor y del dataset de seguridad utilizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del uso recae en el integrador.
- Cuantizaciones estaticas sin imatrix: el propio cuantizador advierte de que las versiones ponderadas no estan disponibles, lo que puede degradar la calidad en tipos bajos como Q2_K.
- Componente multimodal sin documentar: los ficheros mmproj existen pero no se describe que modalidad cubren ni con que calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mozi-Cyber-4b-GGUF
- Modelo base: https://huggingface.co/MoziLabs/Mozi-Cyber-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mozi-Cyber-4b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
