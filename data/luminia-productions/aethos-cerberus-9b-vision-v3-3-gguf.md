# Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF

## Resumen

AETHOS Cerberus-9B Vision v3.3 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Luminia Privacy Labs (publicado bajo el perfil Luminia-productions en Hugging Face). Se presenta como el "córtex visual y verificador de verdad empírica" de la arquitectura AETHOS Bicameral, un stack en el que un modelo estratega de mayor tamaño se apoya en este modelo de 9.197 millones de parámetros para auditar evidencias visuales, esquemas JSON, interfaces de usuario, diagramas de arquitectura y diferencias de código antes de que se ejecuten acciones.

La versión publicada en este repositorio es una cuantización GGUF en Q8_0 (9,79 GB de pesos) acompañada de un proyector de visión en F16 (0,92 GB), sin cuantización de 4 bits. El modelo está entrenado en BF16 y orientado a tareas de ciberseguridad, verificación estructurada y detección de alucinaciones en pipelines agénticos. Soporta inglés, neerlandés y francés, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual reside en la combinación de un tamaño contenido (9B) con capacidades de visión y verificación estructurada, lo que permite desplegarlo en GPUs de consumo de gama alta (12-16 GB de VRAM) manteniendo precisión de 8 bits, algo poco habitual en modelos multimodales de este rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto-a-texto (transformer con proyector de visión; detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q8_0 para pesos; F16 para el proyector de visión (mmproj) |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj separado en F16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo imagen-texto-a-texto con un proyector de visión separado (mmproj) que se carga junto a los pesos principales en llama.cpp/llama-server. Según la model card, el entrenamiento se realizó en BF16 puro y los pesos del "Vision Merger" se preservaron estrictamente, lo que sugiere que el fusionado de características visuales con el espacio de texto es un componente crítico del diseño. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card menciona un componente denominado "Cortex-Oracle" en los propios pesos (`[PALAMEDES-META]`) construido con "Null-Space orthogonal self-verification", una técnica de autoverificación ortogonal que, según el autor, permite emitir veredictos de alta precisión. No hay documentación técnica pública en la información proporcionada que detalle cómo funciona este mecanismo ni qué métricas respaldan la afirmación. El modelo está etiquetado como orientado a ciberseguridad y verificación de esquemas JSON estructurados.

## Capacidades

- Generación de texto conversacional multimodal (imagen + texto como entrada).
- Inspección de interfaces de usuario, terminales y diagramas de arquitectura.
- Verificación de esquemas JSON estructurados.
- Auditoría de diferencias (diff auditing) de código.
- Detección de alucinaciones sutiles antes de la ejecución de acciones en pipelines agénticos.
- Capacidades multilingües limitadas a inglés, neerlandés y francés.
- Integración compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de modo conversacional.
- No se menciona soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Auditoría de interfaces y terminales en pipelines de automatización: el modelo puede recibir capturas de pantalla de una UI o de una terminal y verificar que el estado mostrado coincide con el esperado antes de que un agente ejecute la siguiente acción, gracias a su entrenamiento específico en inspección visual.
- Verificación de esquemas JSON en producción: se usa como validador semántico que recibe una imagen o texto con un JSON generado y comprueba su conformidad con el esquema, detectando campos inventados o valores inconsistentes.
- Revisión de diagramas de arquitectura: permite comparar un diagrama de arquitectura visual con la descripción textual de un sistema para detectar discrepancias, útil en revisiones de diseño.
- Detección de alucinaciones en stacks bicamerales: actúa como verificador independiente de un modelo estratega mayor, revisando las evidencias visuales o empíricas que respaldan una respuesta antes de que se emita.
- Auditoría de cambios de código con evidencia visual: en revisión de pull requests, puede inspeccionar capturas de tests o salidas de CI y contrastarlas con el diff para señalar incoherencias.
- Soporte en ciberseguridad y análisis de capturas: dado su etiquetado en ciberseguridad, puede analizar capturas de pantalla de paneles, alertas o registros visuales para clasificar y resumir incidentes.
- Despliegue local con privacidad: al ejecutarse en GGUF con llama.cpp en GPUs de 12-16 GB, encaja en escenarios donde los datos visuales no pueden salir de la infraestructura del cliente, algo coherente con el nombre "Luminia Privacy Labs".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-16 GB según la model card, con pesos Q8_0 de 9,79 GB más proyector de visión F16 de 0,92 GB y overhead de contexto KV cache.
- GPU recomendadas: el autor indica `-ngl 99` (descarga completa en GPU) y un rango de 12-16 GB; encaja en RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100 y H100.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090 según disponibilidad). En GPUs de 12 GB requeriría reducir contexto o descargar parcialmente capas.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card), y por el formato GGUF es compatible con Ollama y otros runners de llama.cpp. No se menciona vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa `-c 32768 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`, lo que sugiere un uso de un solo slot con flash attention y KV cache cuantizada en Q8_0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos competidores en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, se trata de un modelo multimodal de ~9B parámetros en GGUF con licencia Apache 2.0, categoría en la que existen alternativas de otros autores, pero no se incluyen aquí datos verificables para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| AETHOS Cerberus-9B Vision v3.3 | ~9,2B | 32.768 | Apache 2.0 | GGUF (Q8_0 + F16 mmproj) | No disponibles |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en inglés, neerlandés y francés, es probable un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: aunque el modelo se presenta como verificador de alucinaciones, no hay benchmarks públicos que respalden esa afirmación; debe validarse en el caso de uso concreto.
- Limitaciones de contexto e idioma: contexto de 32.768 tokens según el ejemplo de despliegue; solo tres idiomas soportados explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; el mecanismo "Cortex-Oracle" y la "Null-Space orthogonal self-verification" no están documentados técnicamente en la información proporcionada y deben tratarse como afirmaciones del autor no verificadas.
- La cuantización Q8_0 sin Q4 implica un tamaño de repo de 10,7 GB, lo que limita el despliegue en GPUs de menos de 12 GB.
- No se menciona soporte de tool calling ni de agentes multi-paso, lo que puede requerir capas adicionales de orquestación.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Modelo flagship relacionado: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Eval harness: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Sitio del autor: https://luminiaproductions.com
