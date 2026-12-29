# alesha-pro/Hy4.1-Flash-Uncensored

## Resumen

Hy4.1-Flash-Uncensored es un paquete de distribucion (no un modelo entrenado desde cero) publicado por el usuario alesha-pro el 26 de diciembre de 2026. Empaqueta cuantizaciones GGUF del modelo base tencent/Hy4.1-flash, un MoE de 224.000 millones de parametros con 256K tokens de contexto, capacidad de vision, modo de razonamiento y tool calling, junto con artefactos auxiliares: un control vector de rechazo de rango 3, un drafter especulativo DFly2.1 y una tabla de n-gramas Engram para streaming desde NVMe.

El objetivo declarado es ejecutar el modelo base sin modificar sus pesos ("100% untouched") pero con supresion de rechazos activable mediante un flag (`--cvec`) en tiempo de ejecucion, evitando las perdidas de calidad asociadas a tecnicas de abliteration que alteran pesos de forma permanente. El paquete se distribuye con el motor de inferencia propio Tundra v0.1.0 (repo de alesha-pro), con binarios precompilados para Linux x86_64 y Windows 10/11 x64, pensado para GPU Ampere de 24 GB (RTX 3090, RTX A6000) en configuraciones de 1, 2 o 4 tarjetas.

Es relevante ahora porque propone una via distinta para acceder a modelos MoE de gran tamano en hardware consumer: soporte de SSD/NVMe y streaming de la tabla Engram que ahorra aproximadamente 59 GB de RAM del sistema, decodificacion especulativa y tensor parallelism nativo, con servidor compatible con la API de OpenAI. No hay datos publicados de benchmarks ni de idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con encoder de vision BF16; arquitectura del modelo base tencent/Hy4.1-flash |
| Parametros totales | 224B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | GGUF: variantes Maya-XS-8GB, Maya-XS, Maya-S, Maya-M, Maya-L y AngelSlim IQ2_AH, Q3_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" del modelo base) |
| Formato de pesos | GGUF (libreria gguf); encoder de vision en BF16 (mmproj-Hy4.1-flash-bf16.gguf) |
| Tamano del repo | 697,8 GB |
| Descargas / likes | 5124 / 5 |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4.1-flash |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE de 224B parametros con 256K tokens de contexto, definido en tencent/Hy4.1-flash. El autor del paquete no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; toda esa informacion queda fuera de la model card disponible. Tampoco se indican los parametros activos por token.

Lo destacable tecnicamente es la capa de servicios que anade el paquete sobre los pesos sin modificar: un control vector de rango 3 de 42 capas (1,6 MB) que suprime rechazos en respuestas instantaneas y en el razonamiento (etiquetas think), desactivable mediante `--cvec`; un drafter especulativo DFly2.1 cuantizado en Q8_0 (908 MB) que, segun el autor, acelera 2-3x la generacion con calidad exacta; y una tabla de n-gramas Engram de 63 GB que se transmite desde SSD para reducir aproximadamente 59 GB el uso de RAM del sistema. El motor Tundra v0.1.0 aplica tensor parallelism nativo con `--tp 2` y `--tp 4`, y expone `/v1/chat/completions` compatible con OpenAI.

## Capacidades

- Generacion de texto con contexto de 256K tokens.
- Razonamiento en modo "thinking" (mencionado en la model card como etiquetas think en el drafter).
- Vision entrada de imagenes y texto (pipeline image-text-to-text, encoder BF16 incluido).
- Tool calling / function calling.
- Decodificacion especulativa mediante drafter DFly2.1.
- Streaming de pesos y n-gramas desde NVMe SSD.
- Servidor compatible con OpenAI para integrarse en Open WebUI, Cursor, Claude Code, SillyTavern y clientes Python.
- Supresion de rechazos activable y desactivable por flag en tiempo de ejecucion, sin degradar pesos.
- Capacidades multilingues: no disponibles como lista explicita en la ficha.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos largos, contratos o historiales extensos gracias a su ventana de 256K tokens, y el servidor compatible con OpenAI permite conectarlo a plataformas existentes sin adaptar clientes.
- Analisis de documentos con imagenes: al soportar image-text-to-text con encoder BF16, puede extraer datos de facturas, tickets, capturas de pantalla o graficos y razonar sobre ellos, por ejemplo en revisiones de gastos o moderacion de contenido visual.
- Asistente de codigo en IDE: con tool calling y contexto largo, se integra en Cursor o Claude Code para tareas de refactorizacion de repositorios completos, explicacion de codigo y generacion de tests, manteniendo el contexto del proyecto en la ventana de 256K tokens.
- Generacion de texto sin filtros editoriales en aplicaciones creativas: la supresion de rechazos activable via control vector resulta uti para escritura de ficcion, guiones o roleplay en SillyTavern, donde se desea el modelo completo sin respuestas evasivas.
- Investigacion sobre comportamiento y seguridad: el control vector de rango 3 permite comparar respuestas con y sin supresion de rechazos en el mismo modelo y el mismo prompt, lo que facilita estudios controlados sin descargar checkpoints duplicados.
- Despliegue en laboratorios con hardware limitado: con una RTX 3090 de 24 GB y 64 GB de RAM mas SSD NVMe, se puede servir el modelo con contextos largos usando las variantes Maya-XS-8GB o Maya-S, util para prototipos en campus o equipos pequenos.
- Procesamiento por lotes de prompts largos: el prefill citado de hasta 1.992 tok/s permite ingerir grandes volumenes de texto en una pasada, por ejemplo para resumenes masivos o busqueda semantica asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo declara metricas de velocidad y consumo dentro del motor Tundra:

| Configuracion | Variante | Generacion | Prefill | Notas |
|---|---|---|---|---|
| 1x 24 GB GPU (RTX 3090) | Maya-XS-8GB / Maya-S | 27-35 tok/s | 1.100+ tok/s | Contexto 256K con 64 GB RAM y NVMe |
| 2x 24 GB GPU | Maya-XS-8GB | 139 tok/s | no disponible | 100% en VRAM, contexto 256K |
| 2x 24 GB GPU | Maya-S | 95 tok/s | no disponible | Mejor precision que XS-8GB |
| 4x 24 GB GPU | Maya-S | 147 tok/s | no disponible | 100% en VRAM |
| 4x 24 GB GPU | AngelSlim Q3_K | 117 tok/s | no disponible | Contexto 256K |

## Requisitos de hardware

- Trunk de pesos segun variante: Maya-XS-8GB 43,6 GB; Maya-XS 44,8 GB; Maya-S 53,0 GB; Maya-M 68,4 GB; Maya-L 89,5 GB; AngelSlim IQ2_AH 71,6 GB; Q3_K 92,0 GB; Q4_K_M 105,0 GB. Adicionalmente, carpeta Engram de 63 GB y drafter de 908 MB.
- GPU objetivo del motor: Ampere (`sm_86`), es decir RTX 30 series y RTX A6000. CUDA 12.8 runtime y driver NVIDIA actualizado.
- Configuraciones soportadas: 1x, 2x o 4x GPU de 24 GB. En 2 y 4 tarjetas las variantes XS-8GB y Maya-S/Q3_K caben completas en VRAM.
- Maquinas con 128 GB+ de memoria unificada o workstation: recomendadas para Maya-L y Q4_K_M.
- Requisito de RAM del sistema: 64 GB o mas, ya que el streaming de Engram ahorra aproximadamente 59 GB de RAM.
- Almacenamiento: NVMe SSD recomendado para los pesos y la tabla Engram.
- Opciones de despliegue: Tundra v0.1.0 (Linux x86_64 y Windows 10/11 x64, binarios precompilados). El paquete es GGUF, por lo que en teoria es compatible con motores GGUF, aunque la ficha solo documenta y soporta Tundra.
- Throughput y latencia declarados: hasta 160 tok/s en 4x RTX 3090, hasta 1.992 tok/s de prefill, y entre 27 y 139 tok/s segun configuracion.

## Comparativa con modelos similares

No se proporcionan datos de benchmarks ni de modelos comparables en la informacion disponible. La unica alternativa documentada es el modelo base tencent/Hy4.1-flash sin empaquetar:

| Aspecto | Hy4.1-Flash-Uncensored | tencent/Hy4.1-flash |
|---|---|---|
| Parametros | 224B MoE | 224B MoE |
| Contexto | 256K | 256K |
| Vision | Si (encoder BF16 incluido) | Si (segun model card base) |
| Tool calling | Si | Si |
| Supresion de rechazos | Control vector activable por flag, sin modificar pesos | No incluida |
| Drafter especulativo | DFly2.1 Q8_0 (908 MB) | No incluido |
| Cuantizaciones GGUF | Múltiples (Maya, AngelSlim) | No disponibles en el paquete |
| Licencia | tencent-hy-license (hereda la del base) | tencent-hy-license |
| Motor de referencia | Tundra v0.1.0 | No disponible |

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: hereda la licencia tencent-hy-license del modelo base, cuyos terminos de uso comercial, redistribucion y atribucion deben revisarse antes de produccion.
- La supresion de rechazos elimina filtros de seguridad del modelo; el contenido generado en modo uncensored puede ser ofensivo, ilegal o inseguro, y el operador asume la responsabilidad.
- No hay resultados de benchmarks publicados; no se puede verificar la afirmacion de "cero degradacion de pesos" ni la fidelidad de las cuantizaciones Q3_K, Q4_K_M o IQ2_AH frente al modelo original.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinacion; el comportamiento multilingue no esta documentado.
- Requisitos de hardware elevados: 64 GB o mas de RAM, SSD NVMe y al menos una GPU Ampere de 24 GB; en GPU anteriores o de menos VRAM no esta soportado.
- El motor Tundra es un proyecto propio del autor, en version v0.1.0, sin historial publico de mantenimiento ni auditoria; la dependencia de un motor especifico limita la portabilidad.
- El control vector de 42 capas es una tecnica ad hoc: puede afectar a la coherencia en dominios sensibles o a la capacidad de seguir instrucciones de seguridad, y no hay evaluaciones que lo cuantifiquen.
- El repo ocupa 697,8 GB; descargar solo las variantes necesarias mediante `--include` es imprescindible para evitar consumos de disco inviables.
- El tag `uncensored` y el uso de abliteration implican que el modelo no debe exponerse a usuarios finales sin moderacion de salida.

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/Hy4.1-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio del motor Tundra: https://github.com/alesha-pro/Tundra
- Release v0.1.0 de Tundra: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
