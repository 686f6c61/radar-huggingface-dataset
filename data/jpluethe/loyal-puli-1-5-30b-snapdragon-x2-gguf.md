# Jpluethe/Loyal-Puli-1.5-30B-Snapdragon-X2-GGUF

## Resumen
Loyal Puli 1.5 30B Snapdragon X2 GGUF es un empaquetado experimental de cuantización Q2_X2 derivado de LoyalAI/Loyal-Puli-1.5-30B-GGUF, preparado por Jpluethe para ejecutarse en CPU ARM64 Linux con soporte de instrucciones de producto punto, orientado a plataformas Snapdragon X2. El repositorio contiene 312 matrices ternarias repartidas en cuatro planos de 2 bits por cada 256 pesos, conservando las ganancias y escalas originales, y utiliza un tipo de tensor privado (145) que requiere una versión personalizada de llama.cpp (b13449). No aporta entrenamiento ni ajuste fino adicional: es una reempaquetado para inferencia local.

El modelo base es un modelo conversacional de aproximadamente 27.875.486.208 parámetros de pesos, con 8,8 GB de tamaño de repositorio. La relevancia actual radica en la exploración de inferencia de modelos de ~28B en equipos ARM64, incluyendo la NPU Hexagon y GPU Adreno de Snapdragon X2, mediante un formato optimizado para descompresión rápida. Es un repositorio experimental, sin validación general extensa ni resultados de benchmarks públicos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Loyal Puli 1.5 30B), pesos mayoritariamente ternarios en cuantización Q2_X2 |
| Parametros totales | 27.875.486.208 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_X2 (cuatro planos de 2 bits por 256 pesos en 312 matrices ternarias; tipo de tensor privado 145) |
| Idiomas soportados | No disponible |
| Licencia | no-anthropic-license-v1.0 (con componentes Apache 2.0, política de uso Meta y runtime MIT) |
| Formato de pesos | GGUF (con manifiesto JSON asociado) |

## Arquitectura y entrenamiento
El modelo base Loyai Puli 1.5 30B se distribuye como GGUF conversacional de generación de texto, con 27,875 mil millones de parámetros de pesos completos. La variante Snapdragon X2 de Jpluethe reempaqueta 312 matrices ternarias en una codificación Q2_X2 que conserva las ganancias y escalas del original, usando cuatro planos de 2 bits por cada 256 pesos para facilitar la descompresión en hardware ARM64 con soporte de dot product. El tipo de tensor 145 es específico de este build y puede ser rechazado o malinterpretado por aplicaciones GGUF estándar.

No se especifica en la information disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones arquitectónicas más allá de la cuantización ternaria y el formato de empaquetado. El autor indica que no hay entrenamiento ni fine-tuning adicionales en este repositorio: es únicamente un reempaquetado del modelo base. Se requiere un runtime llama.cpp personalizado (b13449) para cargarlo correctamente.

## Capacidades
- Generación de texto conversacional en formato multi-turno.
- Capacidad de seguir instrucciones cortas y responder preguntas simples.
- Inferencia local en CPU ARM64 Linux con soporte de instrucciones de dot product.
- Compatibilidad con la infraestructura GGUF de llama.cpp únicamente mediante el runtime personalizado b13449.
- Se mencionan experimentos separados con Hexagon (NPU) y Adreno (GPU), pero requieren herramientas adicionales no incluidas.
- No se han documentado capacidades específicas de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso
- Inferencia local en equipos ARM64: despliegue de un modelo de ~28B en portátiles o dispositivos con Snapdragon X2 utilizando el runtime x2 y el formato Q2_X2, reduciendo el peso a 8,8 GB de repositorio para ejecución en memoria.
- Prototipado de asistentes conversacionales en CPU: usar el modelo con ventanas cortas (por ejemplo, 512 tokens y 96 tokens de salida, como en el ejemplo de lanzamiento) para tareas simples de preguntas y respuestas.
- Evaluación de cuantización ternaria: estudiar el impacto de la codificación Q2_X2 frente a la versión NEON original mediante pruebas de concordancia de logits y de continuación de prefijos.
- Investigación educativa sobre formatos GGUF experimentales: analizar tipos de tensor privados, manifiestos JSON y verificación de integridad con SHA256SUMS.
- Pruebas de rendimiento en hardware ARM64: medir throughput y latencia en CPUs con dot product, y comparar con el runtime NEON original.
- Validación de pipelines de conversión: comprobar la compatibilidad de aplicaciones GGUF estándar y documentar qué herramientas rechazan o interpretan mal el tensor 145.
- Experimentación con aceleradores Snapdragon: desarrollar flujos separados para ejecutar parte del cómputo en Hexagon o Adreno, aunque no forman parte del repositorio entregado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente pruebas de validación limitadas: coincidencia con el runtime NEON original en 13 prompts cortos y 8.890.112 logits FP32, y 7 de 8 sondas de continuación cumplieron reglas estrictas de prefijo; una respuesta en Python incluyó un marcador de prompt adicional. El autor advierte que estas pruebas no establecen calidad general, fiabilidad de contexto completo ni velocidad sostenida.

## Requisitos de hardware
- VRAM/RAM estimada: el repositorio ocupa 8,8 GB; la inferencia en CPU requiere almacenar el GGUF y el manifiesto JSON en disco y cargar una fracción en memoria, aunque no se especifica el consumo exacto de RAM.
- CPU: ARM64 Linux con soporte de instrucciones de dot product. Se recomienda usar al menos 4 hilos según el ejemplo `--threads 4`.
- GPU: no se especifica compatibilidad con GPU estándar; el autor menciona experimentos separados con Adreno que requieren herramientas adicionales.
- NPU: se mencionan experimentos con Hexagon, también con herramientas separadas no incluidas.
- Opciones de despliegue: llama.cpp personalizado b13449 (build x2), lanzador `./puli --mode x2 --threads 4 --ctx 512 --tokens 96`.
- Latencia y throughput: no disponibles; el autor advierte de que un benchmark previo congeló la máquina de desarrollo y que las pruebas cortas no establecen velocidad sostenida.
- Cabe en GPU de consumo: no disponible; no se documenta soporte CUDA ni Metal en esta información.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos comparativos con otros modelos de la misma categoría, tamaño o tarea.

## Limitaciones y advertencias
- Repositorio experimental sin validación general de calidad, fiabilidad de contexto completo ni velocidad sostenida.
- Requiere un runtime llama.cpp personalizado (b13449); las aplicaciones GGUF estándar pueden rechazar o interpretar mal el tipo de tensor privado 145.
- No hay datos sobre sesgos, idiomas soportados, contexto máximo ni alucinación.
- Licencia no-anthropic-license-v1.0: restringe el uso por parte de Anthropic, la integración con productos de Anthropic y el uso del modelo o sus salidas para mejorar dichos productos; revisar secciones 10 y 11 antes de su uso.
- Es necesario conservar el crédito de modelo modificado en interfaces de usuario, salida CLI, respuestas de API y documentación según corresponda.
- Componentes con licencias adicionales: Apache 2.0, política de uso de Meta y licencia MIT del runtime para código original del proyecto.
- Este build comunitario no cuenta con respaldo oficial.
- Verificar los archivos descargados contra SHA256SUMS antes de su uso.
- No se garantiza el cumplimiento de las pruebas de prefijo en todas las continuaciones; se documentó al menos una respuesta con marcador de prompt adicional.
- El rendimiento en Hexagon y Adreno no está incluido en el flujo principal y requiere herramientas separadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Jpluethe/Loyal-Puli-1.5-30B-Snapdragon-X2-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Sitio del autor original: https://loyal.ai
- Runtime llama.cpp personalizado y notas X2: https://github.com/JLuethe/snapdragon-x2-loyal-puli-1.5/blob/main/X2.md
- Condiciones de prueba y limitaciones: https://github.com/JLuethe/snapdragon-x2-loyal-puli-1.5/blob/main/VALIDATION.md
- Licencia Loyal (LICENSE-NAL.txt): https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/blob/1942c4667ec1ac4ba2c64513739f3b99390ab983/LICENSE-NAL.txt
- Archivos NOTICE, LICENSE (Apache 2.0) y USAGE_POLICY.md: incluidos en el repositorio de Hugging Face del modelo
