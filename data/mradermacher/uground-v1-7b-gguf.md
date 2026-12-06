# mradermacher/UGround-V1-7B-GGUF

## Resumen

UGround-V1-7B-GGUF es la versión cuantizada en formato GGUF del modelo UGround-V1-7B, desarrollado originalmente por el grupo OSUNLP (Ohio State University NLP). El modelo base es un modelo multimodal especializado en *visual grounding* (localización visual de elementos): dada una imagen o una captura de pantalla y una instrucción en lenguaje natural, el modelo devuelve las coordenadas del elemento de la interfaz o de la imagen al que se refiere la instrucción. Esta capacidad es la base de los agentes que operan interfaces gráficas (GUI agents), automatización de escritorio, testing de interfaces y navegación web autónoma.

Esta ficha describe la conversión a GGUF realizada por mradermacher, que permite ejecutar el modelo en CPU y en GPUs de consumo mediante llama.cpp y herramientas compatibles. El modelo base tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y se distribuye bajo licencia Apache 2.0. La cuantización facilita el despliegue local sin necesidad de infraestructura de GPU de datacenter, manteniendo el rango completo de cuantizaciones desde Q2_K hasta f16.

Es relevante ahora porque los agentes de interfaz gráfica están cobrando protagonismo en automatización de flujos de trabajo, y disponer de un modelo de grounding de 7B ejecutable localmente reduce costes y dependencia de APIs externas. El repo ocupa 68,1 GB porque incluye todas las variantes de cuantización en un mismo repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base UGround-V1-7B); detalles de la arquitectura interna no disponibles en la información proporcionada |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base UGround-V1-7B más allá de que es un modelo multimodal de 7,6 mil millones de parámetros. Por el nombre y la categoría (visual grounding para agentes GUI) se trata de un modelo que combina un codificador visual con un modelo de lenguaje para producir coordenadas de localización a partir de instrucciones en lenguaje natural. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La aportación de esta ficha concreta es la cuantización GGUF realizada por mradermacher mediante `convert_type: hf` y `output_tensor_quantised: 1` (según los metadatos de la model card). Se ofrecen cuantizaciones estáticas en este repositorio y cuantizaciones ponderadas/imatrix en el repositorio complementario `mradermacher/UGround-V1-7B-i1-GGUF`. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Visual grounding: localización de elementos en imágenes y capturas de pantalla a partir de instrucciones en lenguaje natural, devolviendo coordenadas.
- Procesamiento multimodal: combina entrada visual con texto (etiqueta `multimodal` en la model card).
- Orientado a agentes de interfaz gráfica: pensado para que un agente identifique dónde pulsar, escribir o interactuar en una UI.
- Conversacional: la etiqueta `conversational` indica soporte de formato de diálogo.
- Compatible con endpoints: etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión general o audio: no disponible en la información proporcionada (solo se confirma la capacidad multimodal de grounding).

## Casos de uso

- Automatización de agentes GUI: el modelo recibe una captura de pantalla y una instrucción como "pulsa el botón de enviar" y devuelve las coordenadas del elemento, permitiendo a un agente ejecutar la acción mediante un controlador de ratón/teclado.
- Testing automatizado de interfaces: en pipelines de QA, el modelo localiza elementos por descripción semántica en lugar de por selectores frágiles, lo que hace las pruebas más robustas frente a cambios de DOM o de layout.
- Navegación web autónoma: integrado en un agente de navegador, permite identificar enlaces, campos de formulario y botones a partir de instrucciones en lenguaje natural sobre la página renderizada.
- Asistentes de accesibilidad: localización de controles en pantalla para usuarios con dificultades motoras, traduciendo instrucciones verbales en coordenadas de interacción.
- Automatización de escritorio y RPA: sustitución de grabaciones de macros por instrucciones semánticas que el modelo traduce a posiciones sobre la pantalla, con mayor tolerancia a cambios de resolución o tema.
- Anotación de datasets de UI: generación automática de bounding boxes o puntos de interés sobre capturas para construir datasets de entrenamiento de otros modelos de grounding.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (4,6-4,8 GB), puede ejecutarse en equipos sin GPU de datacenter para prototipado y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB.
- GPU recomendadas: no especificadas en la información proporcionada. Por tamaño, las cuantizaciones Q4 caben en GPUs de consumo con 8 GB de VRAM; Q8_0 requiere 10-12 GB; f16 requiere 16 GB o más.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K_S y Q4_K_M (recomendadas como "fast, recommended" en la model card) caben en GPUs de 8 GB como la RTX 3060 Ti, RTX 4060 Ti o superiores.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras). El modelo base está etiquetado con la librería `transformers`, pero esta versión GGUF está pensada para motores GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de grounding que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Alcance funcional: es un modelo especializado en visual grounding, no un modelo de propósito general; no debe esperarse generación de texto libre, código o razonamiento general de alta calidad.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al operar sobre interfaces gráficas puede heredar sesgos de los datos de entrenamiento del modelo base (no detallados).
- Riesgo de alucinación: como todo modelo de grounding, puede devolver coordenadas plausibles pero incorrectas cuando el elemento descrito no existe o es ambiguo; conviene validar las salidas en producción.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original (osunlp/UGround-V1-7B) por si añade condiciones adicionales.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que dificulta planificar el tamaño de las capturas o secuencias de entrada.
- Cuantizaciones de baja calidad: la model card advierte que Q3_K_M es de "lower quality"; para producción se recomienda Q4_K_M o superior.
- Este repositorio es una conversión de terceros (mradermacher), no la distribución oficial del autor original del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/UGround-V1-7B-GGUF
- Modelo base original: https://huggingface.co/osunlp/UGround-V1-7B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/UGround-V1-7B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#UGround-V1-7B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
