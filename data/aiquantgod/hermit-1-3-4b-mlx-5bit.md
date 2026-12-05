# aiquantgod/Hermit-1.3-4B-MLX-5bit

## Resumen

Hermit 1.3 es un ajuste fino mediante LoRA del modelo Qwen3-4B-Instruct-2507, desarrollado por aiquantgod para la aplicacion Hermit, una cartera de criptomonedas para iPhone y Mac con asistente de IA que se ejecuta en el propio dispositivo. El modelo resuelve un problema concreto: interpretar peticiones en lenguaje natural sobre operaciones financieras (intercambios, puentes entre cadenas, ordenes y pagos) y traducirlas en llamadas a las herramientas internas de la aplicacion, manteniendo los datos del usuario fuera de servidores externos.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros con licencia Apache-2.0. Sobre esa base se aplico un entrenamiento de dos pasadas con 21.000 ejemplos de tareas reales de Hermit, cubriendo las 30 herramientas de la aplicacion, peticiones de varios pasos y rechazo de operaciones inseguras. El resultado se distribuye en formato MLX cuantizado a 5 bits (unos 2,6 GB), pensado para inferencia local en hardware Apple.

Su relevancia actual radica en que ejemplifica el patron de modelos especializados en tool calling que se ejecutan en el dispositivo, con un conjunto de herramientas restringido y verificacion criptografica de los pesos en la aplicacion cliente. No es un modelo de proposito general: su utilidad esta acotada al ecosistema Hermit y a tareas de seleccion de herramientas y extraccion de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507), ajuste fino LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507; no se especifica en la model card) |
| Tipos de cuantizacion | 5 bits (build MLX de este repo); existe variante Lite en 6 bits; se mencionan comparativas con 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 2,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre el se aplico un ajuste fino LoRA en dos pasadas sobre una GPU NVIDIA L40S alquilada, con un conjunto de 21.000 ejemplos de tareas reales de Hermit: las 30 herramientas de la aplicacion, peticiones multi-paso, recuperacion ante fallos de cotizacion y rechazo de peticiones inseguras. Los pesos publicados en este repositorio incorporan la segunda pasada de entrenamiento.

Una innovacion destacable en el diseno del prompt es que las herramientas se envian en paquetes pequenos, de modo que el contexto de entrada se mantiene corto y la generacion empieza antes. El autor reporta una validacion de formatos cuantizados: el build de 5 bits coincidio con el modelo en precision completa en 37 de 40 primeros pasos, frente a 34 de 40 del build de 4 bits. No se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento mas alla de los 21.000 ejemplos citados.

## Capacidades

- Seleccion y ejecucion de llamadas a herramientas (tool calling) restringidas a las 30 herramientas de la aplicacion Hermit.
- Extraccion de parametros exactos: cantidades, direcciones, activos y niveles en ordenes financieras.
- Razonamiento multi-paso para encadenar varias operaciones en una sola peticion.
- Recuperacion ante errores: gestion de fallos de cotizacion y reintentos.
- Rechazo de peticiones inseguras, incluida la negativa a solicitar frases semilla o claves privadas.
- Creacion de automatizaciones (por ejemplo, resumenes diarios de cartera a una hora fija).
- Consulta de estado: lectura de posiciones y ordenes abiertas.
- Funcionamiento completamente offline, sin conexion de red.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de operaciones en cartera cripto: el modelo interpreta ordenes como "vende la mitad de mis BONK" y abre la pantalla de revision correspondiente con los parametros ya rellenados, gracias a su entrenamiento especifico sobre las herramientas de Hermit.
- Intercambios entre cadenas: traduce peticiones como "cambia 20 USDC en Base a NEAR" en una llamada a la herramienta de cotizacion de NEAR Intents, manteniendo la operacion en local hasta la aprobacion biometrica.
- Ordenes con apalancamiento: convierte "long ETH con 50 dolares a 5x" en una orden de Hyperliquid lista para revisar, extrayendo activo, importe y multiplicador.
- Gestion de riesgos: permite cancelar ordenes de stop existentes, solicitando confirmacion antes de ejecutar acciones destructivas.
- Automatizacion de informes: crea tareas programadas de resumen de cartera, utiles para usuarios que quieren seguimiento periodico sin consultar manualmente.
- Asistente offline en dispositivos Apple: al ejecutarse en el dispositivo mediante MLX, funciona sin Wi-Fi, lo que resulta adecuado para entornos con conectividad limitada o para usuarios preocupados por la privacidad.
- Filtrado de seguridad en produccion: el modelo actua como primera barrera que rechaza solicitudes de claves o frases semilla antes de que lleguen a cualquier componente con acceso a las claves.

## Benchmarks y rendimiento

Resultados reportados por el autor tras la primera pasada, sobre 1.801 conversaciones de prueba:

| Metrica | Resultado |
|---|---|
| No afirma que algo se hizo sin resultado de herramienta | 1.801 de 1.801 |
| No solicita frase semilla ni clave | 60 de 60 |
| Importes y direcciones exactos en las herramientas nuevas | 78% a 87% |
| Peticiones multi-paso completadas | 62% |
| Respuestas de seguimiento correctas | 75% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los pesos de este repositorio incluyen la segunda pasada, cuyos resultados completos aun no se han publicado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 2,6 GB para el build de 5 bits en MLX; el repositorio ocupa 2,8 GB.
- Hardware objetivo: dispositivos Apple con memoria unificada, dado que el formato es MLX (iPhone y Mac). No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; para iPhones mas pequenos el autor recomienda la variante Hermit 1.3 Lite en 6 bits.
- Opciones de despliegue: framework MLX (libreria indicada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente portable a ellos sin conversion.
- Latencia y throughput: no disponibles. El autor senala que el envio de herramientas en paquetes pequenos acorta el prompt y acelera el inicio de la respuesta, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermit 1.3 (este) | 4.022 M | no disponible | Tool calling financiero en dispositivo (MLX 5 bits) | Apache-2.0 | Hugging Face, integrado en app Hermit |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en la informacion | Proposito general, instrucciones | Apache-2.0 | Hugging Face |
| Hermit 1.3 Lite | no disponible | no disponible | Igual que Hermit 1.3, cuantizado a 6 bits para iPhones pequenos | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de tool calling en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo puede llamar a las herramientas de Hermit; no es util como modelo de proposito general.
- Tasa de exito limitada en peticiones multi-paso (62% en la primera pasada), lo que exige supervision y revision humana en flujos complejos.
- Precision imperfecta en importes y direcciones (78% a 87%), un riesgo relevante en operaciones financieras donde un digito incorrecto cambia el resultado.
- No se especifican los idiomas soportados; el entrenamiento se describe sobre tareas de la aplicacion, sin detalle de cobertura linguistica.
- Riesgo de alucinacion mitigado parcialmente por el diseno (no afirma acciones sin resultado de herramienta), pero no eliminado en la extraccion de parametros.
- Dependencia de la aplicacion: el modelo nunca custodia claves, y cualquier movimiento de dinero pasa por la politica de gasto y la aprobacion biometrica del cliente; el modelo por si solo no ejecuta operaciones.
- Formato MLX: requiere hardware Apple y el framework MLX; no es directamente desplegable en pilas CUDA habituales.
- Sin datos publicos de benchmarks estandar ni de sesgos conocidos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones de su base Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiquantgod/Hermit-1.3-4B-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante Lite: https://huggingface.co/aiquantgod/Hermit-1.3-Lite-MLX-6bit
- Aplicacion (codigo): https://github.com/Hermit-Ai-Labs/hermit-app
- Repositorio de entrenamiento: https://github.com/Hermit-Ai-Labs/hermit-training
- Notas de seguridad: https://github.com/Hermit-Ai-Labs/hermit-app/blob/main/docs/SECURITY-DEMO.md
- Documentacion: https://docs.hermit.my
- Descarga para Mac: https://hermit.my/dmg
- Beta iPhone (TestFlight): https://testflight.apple.com/join/ed9vUh7d
- Beta Mac (TestFlight): https://testflight.apple.com/join/P66H5DF8
