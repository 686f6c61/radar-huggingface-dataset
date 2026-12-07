# dongfangshuo/Easy-TRPG

## Resumen

Easy-TRPG es un modelo de lenguaje de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors) publicado por el usuario dongfangshuo en Hugging Face. Su propósito declarado es el rol conversacional aplicado a partidas de rol de mesa (TRPG, tabletop role-playing games), con soporte explícito para herramientas como SillyTavern y para la generación de narrativa interactiva en chino e inglés. El repositorio incluye tanto pesos en formato safetensors y GGUF como un conjunto de aplicaciones empaquetadas para Windows y Linux que permiten ejecutar el modelo en local sin instalación ni configuración de entorno.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en productos derivados, y está etiquetado como compatible con endpoints conversacionales. La model card no detalla la arquitectura interna más allá de las etiquetas, pero el tamaño de los pesos y el contexto de uso (roleplay, TRPG, SillyTavern) apuntan a un transformer denso de la familia Qwen, coherente con el ecosistema de modelos que el autor referencia en su documentación (Qwen3.8, Qwen4-35B-A3B).

La relevancia actual del proyecto reside en su enfoque de producto: no es solo un checkpoint, sino un paquete de software que incluye motor de inferencia (llama-server y Strata), interfaz React 19, almacenamiento SQLite con FTS5, soporte de tarjetas de personaje de SillyTavern y conexión a APIs externas (OpenAI, Claude, Gemini). Está pensado para usuarios sin conocimientos técnicos que quieren desplegar un modelo local de rol en su propio ordenador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no detallada en la model card; por tamaño y ecosistema, compatible con transformer denso de la familia Qwen) |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles; el autor menciona MoE solo para modelos recomendados externos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo incluye ficheros gguf; el autor recomienda Q4_K_M y Q3_K_M para los modelos de su ecosistema) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna del modelo, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas del repositorio (trpg, roleplay, sillytavern) y el tamaño de los pesos sugieren un transformer denso de aproximadamente 27.000 millones de parámetros, pero no se confirma en la documentación disponible.

El proyecto sí documenta con detalle la infraestructura de despliegue que lo acompaña: motor llama.cpp (versión b12726 en la rama 2.0), motor Strata (v0.2.27 / q4-lite 0.1.74 en la versión 2.2), soporte de CUDA 12 y 13, Vulkan multigráfico con selección de GPU dedicada, cuantización de caché KV q4_0 en escenarios de VRAM ajustada y procesamiento por lotes continuo (batch 2 a 8) en modo profesional. También se menciona una canalización multimodal con extracción de fotogramas de vídeo y pista de audio, aunque no se especifica si el modelo base procesa visión de forma nativa.

## Capacidades

- Generación de texto conversacional orientada a rol e interpretación de personajes.
- Narrativa interactiva de partidas de rol de mesa (TRPG) con reglas, tiradas de dados y paneles de estado.
- Compatibilidad con tarjetas de personaje y presets de SillyTavern.
- Soporte bilingüe chino-inglés en interfaz, guiones y tarjetas integradas.
- Integración con APIs externas (OpenAI, Claude, Gemini) además de inferencia local.
- Gestión de conversaciones multiturno con almacenamiento SQLite WAL y búsqueda full-text FTS5, ramificación y swipe.
- Soporte de modo de razonamiento con etiquetas think (mencionado en las notas de corrección de la versión 2.1).
- Capacidades multimodales en el ecosistema del software (extracción de fotogramas de vídeo, pista de audio, modelos con visión recomendados), aunque no se confirma que este checkpoint concreto las incluya.

## Casos de uso

- Partidas de rol de mesa asistidas por IA: el modelo actúa como director de juego y narrador, gestionando reglas, tiradas y estados de la partida mediante los guiones integrados (por ejemplo, «La torre de la niebla gris», «Puerto Niebla 00:07», «Fisura de neón 2089»).
- Roleplay conversacional con tarjetas de personaje: se integra con SillyTavern para mantener personajes coherentes en conversaciones largas, aprovechando el almacenamiento FTS5 para recuperar contexto histórico.
- Escritura de ficción interactiva: el autor distribuye variantes específicas para novela (Dongfangshuo-27B-Novel), lo que indica que el modelo base se usa para generar narrativa larga con continuidad argumental.
- Despliegue local sin conocimientos técnicos: el paquete incluye Python portátil, llama-server y Strata, de modo que un usuario puede ejecutar el modelo en Windows o Linux sin instalar dependencias ni registrarse en servicios.
- Asistente conversacional bilingüe: útil para usuarios que alternan chino e inglés en una misma sesión, con conmutación de idioma en la interfaz y en los guiones integrados.
- Integración en pipelines de terceros vía API compatible con OpenAI: el modelo puede conectarse a clientes que hablen el protocolo de OpenAI, lo que permite usarlo como backend de aplicaciones existentes.
- Evaluación de modelos de rol en investigación: al estar bajo licencia MIT y con pesos abiertos, sirve para estudiar comportamiento narrativo, coherencia de personaje y sesgos en modelos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica un mínimo de 16 GB de VRAM con GPU de la serie 20 o superior, o bien 8 GB de VRAM más 32 GB de RAM del sistema. Para el modelo de ~27.000 millones en Q4_K_M se recomienda 16 GB de VRAM; para Q3_K_M, 12 GB.
- GPU recomendadas: no se especifican modelos concretos; se menciona compatibilidad con CUDA 12 y 13 y con Vulkan para configuraciones multigráfico.
- ¿Cabe en GPU de consumo? Sí, según el autor, en tarjetas de 12 a 16 GB con cuantizaciones Q3_K_M o Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Strata, APIs externas (OpenAI, Claude, Gemini) y paquetes todo-en-uno para Windows y Linux. No se mencionan vLLM, TGI ni Ollama en la documentación.
- Latencia y throughput: no disponibles. El software incluye un panel de pruebas de rendimiento con telemetría de GPU en tiempo real y procesamiento por lotes continuo de 2 a 8 peticiones en modo profesional.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de seguridad; se desconoce el comportamiento del modelo fuera del dominio de rol.
- El modelo está especializado en rol y narrativa; su rendimiento en tareas de razonamiento general, código o matemáticas no está documentado.
- Idiomas soportados limitados a chino e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- El ecosistema del autor incluye variantes explícitamente etiquetadas como NSFW y «uncensored», lo que puede implicar contenido para adultos y requiere moderación en producción.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El repositorio ocupa 183,7 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los formatos.
- No se especifica la longitud de contexto soportada, dato crítico para planificar conversaciones largas o recuperación de contexto.
- El proyecto depende de un único autor y de actualizaciones frecuentes con cambios de comportamiento entre versiones (2.0, 2.1, 2.1.1, 2.2), lo que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongfangshuo/Easy-TRPG
- Registro de cambios: https://huggingface.co/dongfangshuo/Easy-TRPG/blob/main/CHANGELOG.md
- Paquete Windows: https://huggingface.co/dongfangshuo/Easy-TRPG/resolve/main/AI%E8%B7%91%E5%9B%A2%E5%B7%A5%E4%BD%9C%E5%8F%B0_Windows%E7%BA%AF%E5%87%80%E7%89%88_2.2.zip
- Paquete API: https://huggingface.co/dongfangshuo/Easy-TRPG/resolve/main/AI%E8%B7%91%E5%9B%A2%E5%B7%A5%E4%BD%9C%E5%8F%B0_API%E7%BA%AF%E5%87%80%E7%89%88_2.2.zip
- Paquete Linux: https://huggingface.co/dongfangshuo/Easy-TRPG/resolve/main/AI%E8%B7%91%E5%9B%A2%E5%B7%A5%E4%BD%9C%E5%8F%B0_Linux%E7%BA%AF%E5%87%80%E7%89%88_2.2.tar.gz
- Modelo recomendado Qwen4-35B-A3B (MoE con visión): https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo recomendado Dongfangshuo-27B-v4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4
- Modelo recomendado Dongfangshuo-27B-Novel: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel
- Modelo recomendado Dongfangshuo-Flash-Next: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-Flash-Next-NSFW
