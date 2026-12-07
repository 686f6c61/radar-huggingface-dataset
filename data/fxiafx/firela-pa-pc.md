# fxiafx/firela-pa-pc

## Resumen

firela-pa PC es una distribucion de escritorio de un asistente financiero personal orientado a la independencia financiera temprana (FIRE) que se ejecuta integramente en el dispositivo del usuario. Lo desarrolla el proyecto firela-ai y se publica bajo licencia Apache-2.0. El repositorio combina una aplicacion Python de orquestacion con un router de privacidad basado en reglas legibles (13 reglas, tabla de precedentes y tablas de palabras en JSON), un gateway de redaccion y un motor de simulacion financiera. La pieza estrictamente de modelo es una capa opcional de precision de 1.720.574.976 parametros (1,7B), resultado de un merge de LoRA sobre Qwen3-1.7B, distribuida en formato GGUF.

El problema que aborda es la fuga de datos personales y financieros hacia servicios en la nube: el router decide en local que consultas se quedan en el dispositivo, cuales van a un relé determinista y cuales se envian a la nube tras aplicar una redaccion previa de identificadores. La memoria del agente (supuestos y objetivos FIRE) se guarda en un SQLite local con permisos 0600 y no abandona el equipo; al cloud solo se adjuntan datos agregados del libro de transacciones, nunca el detalle.

Es relevante ahora por su enfoque de "IA personal soberana": el control plane (enrutado, redaccion, memoria y credenciales) permanece en local, el proveedor de nube es intercambiable y la huella por defecto es solo codigo, sin descarga de modelo obligatoria. La capa de 1,7B es un refinamiento opcional para clasificacion de intenciones, no el nucleo del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B mediante merge de LoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1,1 GB) y Q8_0 (1,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 8,8 GB; incluye tambien pc-app.tar.gz e install.sh) |

## Arquitectura y entrenamiento

La capa de modelo es un transformer decoder-only de 1,7B parametros obtenido por merge de un adaptador LoRA afinado para tareas sobre la base Qwen3-1.7B. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. El ajuste se orienta a clasificacion de intenciones dentro del router (consulta de libro de cuentas, chat local y consulta a nube redactada).

La innovacion principal del sistema no reside en el modelo sino en el diseno del router: un motor de reglas como datos (13 reglas, tabla de precedentes y tablas de palabras en JSON plano) que se puede leer e inspeccionar, con tres intenciones definidas y una evaluacion de 370 preguntas con cuatro puertas de validacion superadas. El modelo de 1,7B actua como capa de precision opcional sobre ese enrutado determinista, y el gateway de redaccion elimina identificadores (DNI/documento chino, telefonos, direcciones, nombres, SSN, My Number japones y correo electronico) antes de cualquier llamada a la nube.

## Capacidades

- Clasificacion de intenciones para enrutado local/nube mediante la capa de precision de 1,7B (opcional).
- Enrutado local basado en reglas legibles, sin dependencia de pesos para el funcionamiento por defecto.
- Redaccion de datos personales antes del envio a la nube (identificadores chinos, SSN, telefonos de EE. UU., My Number japones, correo electronico).
- Memoria local del agente en SQLite (0600) para supuestos y objetivos FIRE, guardada solo bajo orden explicita.
- Motor de simulacion FIRE: capitalizacion con retorno real, barrido de sensibilidad a la tasa de retirada y reproduccion de secuencias historicas de estres (ventanas moviles de renta variable y renta fija de EE. UU. 1928-2025, peor inicio en 1966, tasas de supervivencia por ventana).
- Auditoria proactiva sobre el libro propio: sobregasto, gastos elevados e hitos FIRE, renderizada en local.
- Telemetria exclusivamente local en SQLite (0600), sin subida de datos.
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asesoramiento FIRE en el propio equipo: el usuario plantea objetivos de jubilacion y el motor de simulacion calcula capitalizacion con retorno real y supervivencia por ventanas historicas, sin que los datos salgan del dispositivo.
- Consultas sobre el libro de transacciones: las preguntas de tipo ledger se resuelven en local con el token vlt del usuario, de modo que el detalle de las operaciones nunca se envia a la nube.
- Envio seguro de consultas de asesoramiento a la nube: cuando la pregunta requiere capacidad de nube, el gateway de redaccion elimina identificadores y solo adjunta agregados, lo que permite usar proveedores externos sin exponer identidad ni transacciones.
- Sustitucion de proveedor de nube: al ser el proveedor intercambiable y aplicar la redaccion antes de la llamada, una organizacion puede cambiar de API sin rehacer la integracion ni el modelo de datos.
- Auditoria de gasto personal: el sistema revisa sobregastos, gastos elevados e hitos FIRE sobre el libro propio y presenta el resultado en local, util para revisiones periodicas sin fuga de informacion.
- Despliegue en equipos de sobremesa y portatiles de desarrollo: la instalacion por defecto es solo codigo y no exige descargar modelo; la capa de 1,7B en Q4_K_M (1,1 GB) permite anadir clasificacion de intenciones en maquinas modestas con Ollama.
- Evaluacion de arquitecturas de privacidad: investigadores pueden inspeccionar el JSON de reglas y la tabla de precedentes para auditar exactamente que se clasifica en cada nivel, algo imposible con un router basado solo en pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluacion interna de 370 preguntas con cuatro puertas de validacion superadas para el router de reglas, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni de la capa de 1,7B.

## Requisitos de hardware

- VRAM estimada para la capa de precision: aproximadamente 1,1 GB en Q4_K_M y 1,9 GB en Q8_0, mas overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para la capa de 1,7B; no se requieren A100 ni H100 para este componente.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060 en adelante) e incluso en CPU mediante llama.cpp/Ollama.
- Opciones de despliegue: Ollama es el runtime que instala el instalador; al ser GGUF, tambien es compatible con llama.cpp y otros servidores GGUF. La aplicacion de orquestacion es Python de biblioteca estandar (16 ficheros).
- Latencia y throughput: no disponible.
- Requisitos adicionales: macOS, Linux o WSL2; el instalador verifica sha256 del tarball, configura permisos 0600 y excluye el directorio de Time Machine. La generacion de texto por defecto usa qwen2.5:3b-instruct via Ollama, que puede omitirse con --no-gen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| firela-pa PC (capa de precision) | 1,7B | no disponible | Apache-2.0 | Clasificacion de intenciones para router de privacidad en local | GGUF en Hugging Face |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | Apache-2.0 | Modelo generalista multilingue | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | no disponible en la informacion | Apache-2.0 | Modelo generalista de instrucciones, usado como generador por defecto | Ollama / Hugging Face |

La comparacion con alternativas especificas de asesoria financiera local no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que firela-pa es una herramienta de IA y no un asesor financiero con licencia; los resultados de simulacion son analisis de escenarios historicos, no predicciones.
- No hay datos publicos sobre sesgos, tasas de alucinacion ni evaluacion de calidad de la capa de 1,7B; la unica metrica citada es la evaluacion interna del router de reglas.
- Idiomas soportados no disponibles: la redaccion cubre identificadores de China, EE. UU. y Japon, pero no se documenta cobertura linguistica del modelo.
- Longitud de contexto no disponible, lo que impide planificar cargas con conversaciones largas sobre la capa de 1,7B.
- La licencia Apache-2.0 permite uso comercial, pero la redistribucion debe incluir la copia de LICENSE conforme a la seccion 4 y mantener la atribucion a Qwen3-1.7B (Alibaba Cloud / Qwen team).
- El repo pesa 8,8 GB aunque la capa de modelo en Q4_K_M ocupa 1,1 GB; el resto corresponde al tarball de la aplicacion y a la variante Q8_0.
- El sistema depende de credenciales opcionales (vlt y relé) para las funciones de libro y cotizaciones; sin ellas, esas rutas no operan.
- La memoria local y la telemetria usan SQLite con permisos 0600; la seguridad depende de la correcta configuracion de permisos del sistema operativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fxiafx/firela-pa-pc
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo fuente (Apache-2.0): https://github.com/firela-ai/firela-pa
- Instalador referenciado en la model card: https://huggingface.co/firela-ai/firela-pa-pc/resolve/main/install.sh
- Papers, blogs y demos adicionales: no disponible
