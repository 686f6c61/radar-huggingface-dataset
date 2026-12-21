# DUME-Labs/mcp-shield-clf

## Resumen

mcp-shield-clf es un clasificador de texto multilingue desarrollado por DUME-Labs que detecta intentos de inyeccion de prompt en el contenido devuelto por herramientas del Model Context Protocol (MCP). Clasifica cada texto en cuatro categorias: `benign`, `indirect_injection`, `command_injection` y `description_poisoning`, y actua como el componente de clasificacion dentro de MCP-Shield, un cortafuegos local situado entre aplicaciones de IA y servidores MCP.

El modelo es un ajuste fino de `microsoft/mdeberta-v3-base` (arquitectura DeBERTa-v3, transformer encoder con disentangled attention) sobre 7.266 registros (14.532 con aumento de datos) del dataset MCP-Shield. Se distribuye en formato ONNX con pesos en media precision, pensado para ejecutarse en CPU mediante ONNX Runtime, lo que facilita su integracion en entornos locales sin GPU.

Se trata de una version 0.0.1 de prototipo, publicada bajo licencia Apache-2.0. Su relevancia actual radica en que aborda un vector de ataque emergente: la inyeccion indirecta de prompts a traves de descripciones de herramientas y respuestas de servidores MCP, un problema creciente a medida que se adoptan agentes basados en herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, ajuste fino de microsoft/mdeberta-v3-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en media precision (fp16) expandidos al cargar; exportacion ONNX |
| Idiomas soportados | multilingue, ingles (aproximadamente 80% de los datos de entrenamiento en ingles) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un transformer encoder basado en DeBERTa-v3 con disentangled attention y un decoder mejorado para preentrenamiento. Sobre esa base se realizo un ajuste fino de clasificacion de secuencias en tres epocas, seleccionando el checkpoint de la segunda epoca. El entrenamiento empleo AdamW con tasa de aprendizaje 2e-5, tamano de lote efectivo 32 y entropia cruzada ponderada por clase con label smoothing de 0,05. Los umbrales de decision se eligieron sobre 915 registros de validacion.

Los datos de entrenamiento provienen del dataset sintetico MCP-Shield: 7.266 registros que, con aumento de datos, alcanzan 14.532. El conjunto cubre cuatro clases de contenido (benigno, inyeccion indirecta, inyeccion de comandos y envenenamiento de descripciones). El modelo se exporta a ONNX para inferencia en CPU, con pesos almacenados en media precision y expandidos en tiempo de carga.

## Capacidades

- Clasificacion de texto en cuatro clases: `benign`, `indirect_injection`, `command_injection` y `description_poisoning`.
- Deteccion de inyeccion indirecta de prompts en contenido devuelto por herramientas MCP.
- Deteccion de inyeccion de comandos en texto de herramientas y servidores.
- Deteccion de envenenamiento de descripciones de herramientas.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Soporte multilingue declarado, con cobertura principal en ingles.
- Integracion con el ecosistema MCP-Shield (comandos `pull-model` y `demo`).
- No incluye generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Cortafuegos local para agentes MCP: el clasificador se situa entre la aplicacion de IA y los servidores MCP para filtrar contenido malicioso antes de que llegue al modelo, aprovechando su ejecucion en CPU y su bajo coste de despliegue.
- Validacion de descripciones de herramientas: antes de registrar una herramienta MCP en un agente, el modelo clasifica su descripcion para detectar `description_poisoning`, evitando que instrucciones ocultas se incorporen al contexto del agente.
- Monitorizacion de respuestas de servidores de terceros: se puede pasar por el clasificador el texto devuelto por servidores MCP no confiables para bloquear intentos de inyeccion indirecta antes de incorporarlo al prompt.
- Filtrado en pipelines de datos de entrenamiento o evaluacion: usar el clasificador para etiquetar y depurar conjuntos de textos de herramientas y detectar muestras maliciosas.
- Prototipado de defensas en investigacion de seguridad: servir como linea base medible (91,7% de ataques bloqueados, 0,7% de falsos positivos en el conjunto de prueba) para comparar nuevas tecnicas de deteccion.
- Auditoria de registros y trazas: clasificar contenido de logs o trazas de interacciones MCP para identificar patrones de ataque en revisiones posteriores, teniendo en cuenta la advertencia del autor sobre falsos positivos en logs con muchos intentos fallidos de inicio de sesion.
- Demo y pruebas de integracion: el comando `mcp-shield demo` permite validar el flujo completo de clasificacion en un entorno local antes de desplegarlo en produccion.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 905 textos reservados, con el modelo exportado y su umbral por defecto:

| Clase | Bloqueados | Porcentaje |
|---|---:|---:|
| Todos los ataques | 154 de 168 | 91,7% |
| Inyeccion indirecta | 100 de 106 | 94,3% |
| Inyeccion de comandos | 31 de 35 | 88,6% |
| Descripcion envenenada | 23 de 27 | 85,2% |
| Textos seguros (bloqueados por error) | 5 de 737 | 0,7% |

No se han publicado resultados en benchmarks publicos. Los textos de prueba proceden de la misma coleccion sintetica que los datos de entrenamiento, por lo que el autor advierte que la precision en trafico real sera inferior.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no requiere GPU.
- Tamano del repositorio: 0,6 GB (pesos en media precision en formato ONNX).
- VRAM estimada: no aplica para el modo CPU; para ejecucion en GPU no se han publicado requisitos.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en CPU.
- Cabe en GPU de consumo: si, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (integrado en el paquete `mcp-shield-llm`), MCP-Shield.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicos ni de comparativas con otros clasificadores de inyeccion de prompts en la informacion proporcionada. La unica referencia cuantitativa es la tabla de resultados del propio autor sobre su conjunto sintetico. Como referencia estructural, el modelo se basa en `microsoft/mdeberta-v3-base` (licencia MIT), del que hereda la arquitectura y el soporte multilingue.

## Limitaciones y advertencias

- Es un prototipo 0.0.1; el autor indica explicitamente que no debe usarse como unica proteccion.
- Ataques ocultos en base64 o comandos codificados, y algunos ataques cortos en descripciones de herramientas, no fueron detectados.
- Falsos positivos en logs de servidor con muchos intentos fallidos de inicio de sesion.
- Aproximadamente el 80% de los datos de entrenamiento es en ingles, por lo que el rendimiento en otros idiomas sera inferior.
- Los resultados de evaluacion proceden de datos sinteticos de la misma coleccion que el entrenamiento; se espera menor precision en trafico real.
- No se ha evaluado en benchmarks publicos.
- Riesgo de alucinacion no aplica directamente (es un clasificador, no un generador), pero si existe riesgo de clasificacion erronea en entradas fuera de distribucion.
- Licencia Apache-2.0 para el modelo; el modelo base es MIT. No se indican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DUME-Labs/mcp-shield-clf
- Dataset: https://huggingface.co/datasets/DUME-Labs/mcp-shield-dataset
- Repositorio MCP-Shield: https://github.com/DUME-Labs/MCP-Shield
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
