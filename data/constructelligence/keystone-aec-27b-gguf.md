# constructelligence/Keystone-AEC-27B-GGUF

## Resumen

Keystone AEC 27B es un modelo de lenguaje y vision de codigo abierto especializado en el sector de arquitectura, ingenieria y construccion (AEC). Lo desarrolla Constructelligence y se distribuye como cuantizacion GGUF de 4 bits calibrada especificamente sobre texto de construccion, partiendo de los pesos originales de Qwen3.8-27B. El modelo abre y procesa PDF, Excel, IFC y DXF, examina planos y fotos de obra, y responde preguntas de presupuestos, planificacion, contratos, control de costes y obra civil escribiendo y ejecutando codigo Python en lugar de improvisar cifras.

Su relevancia actual radica en que es un modelo denso de 27.320.697.856 parametros que cabe en una sola maquina con unos 20 GB de memoria GPU o unificada, por lo que los ficheros de proyecto nunca salen del equipo. Se publica bajo licencia Apache 2.0, con un runtime abierto compatible con la API de OpenAI y un servidor MCP para integrarse en Claude Desktop o Cursor. Es la version densa y ligera de la familia, acompanando a Keystone AEC 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con proyector de vision multimodal |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor sugerido en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | IQ4_XS (4 bits, calibrada con texto de construccion); proyector de vision en F16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero principal de 15,5 GB y proyector mmproj de 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen3.8-27B, un transformer denso de aproximadamente 27.300 millones de parametros, y se cuantiza a 4 bits (esquema IQ4_XS) con una calibracion especifica para el dominio de construccion. Segun la model card, la precision de 4 bits se coloca utilizando 527 KB de texto de construccion como conjunto de calibracion (imatrix), de modo que la cuantizacion no se optimiza para chat generico sino para el vocabulario y las estructuras propias del sector AEC. El repositorio incluye tambien un proyector de vision en F16 (`mmproj`) que habilita la entrada de imagenes junto con texto.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el proceso de cuantizacion calibrada por dominio y el ecosistema que lo acompana: un runtime compatible con OpenAI que reintenta llamadas a herramientas cortadas, repara imports y rompe bucles de error, ademas de utilidades (`aec_tools.py`) para IFC, DXF y Excel con areas de dibujo conscientes de unidades y un verificador de ediciones.

## Capacidades

- Generacion de texto y razonamiento tecnico orientado a construccion, presupuestos, planificacion y contratos.
- Ejecucion de codigo Python (`run_python`) para realizar aritmetica y calculos de forma verificable en lugar de estimar.
- Procesamiento multimodal de imagenes: planos, dibujos y fotos de obra mediante el proyector de vision.
- Lectura y analisis de ficheros PDF (especificaciones, registros de RFI, ordenes de cambio), Excel (auditorias de presupuestos), IFC (control de calidad de modelos BIM) y DXF (planos).
- Soporte de tool calling y function calling, con hasta 12 turnos por tarea y envio de respuesta estructurada.
- Integracion como agente mediante un servidor MCP que permite a Claude Desktop o Cursor leer ficheros IFC, DXF, Excel y PDF de una carpeta seleccionada.
- Capacidades multilingues limitadas al ingles.
- Modo de razonamiento por turnos con llamadas a herramientas encadenadas (multi-step reasoning).

## Casos de uso

- Presupuestos y mediciones (quantity surveying): el modelo lee ficheros DXF o IFC y calcula areas y cantidades escribiendo Python, con areas de dibujo conscientes de unidades, lo que reduce errores frente a estimaciones a ojo.
- Auditoria de presupuestos en Excel: analiza hojas de calculo y detecta discrepancias o partidas incoherentes, con 12 de 12 tareas resueltas en el conjunto de pruebas de Excel.
- Control de calidad de modelos BIM: revisa ficheros IFC para detectar problemas de modelado, con 12 de 12 tareas resueltas en el conjunto de pruebas de IFC.
- Gestion documental de obra: procesa PDF de especificaciones, registros de RFI y ordenes de cambio para responder consultas contractuales, con 11 de 12 tareas resueltas en PDF.
- Planificacion y control de costes: responde preguntas de programacion de obra y seguimiento de costes combinando calculo en codigo y contexto largo de 32.768 tokens.
- Asistente de obra civil: atiende consultas tecnicas de ingenieria civil con razonamiento paso a paso y ejecucion de calculos.
- Integracion en agentes locales: mediante el servidor MCP, un asistente como Claude Desktop o Cursor puede consultar los ficheros de proyecto de una carpeta concreta sin enviar datos a la nube.
- Analisis de imagenes de obra: cuenta simbolos y delimita zonas de grua en fotos y planos, aunque con rendimiento limitado (15 de 42 tareas de imagen en el modelo estandar).

## Benchmarks y rendimiento

Los resultados publicados por el autor proceden de ConstructBench, con temperatura 0, una ejecucion por tarea y hasta 12 turnos con `run_python`.

Tareas expertas (84 tareas nuevas, semilla 20261216):

| Modelo, con runtime Keystone | Correctas |
|---|---|
| Keystone AEC 35B | 80 / 84 |
| Qwen3.8-27B, fichero estandar | 80 / 84 |
| Keystone AEC 27B (esta build) | 72 / 72 en las 72 tareas finalizadas (84 completas pendientes) |
| Flywheel construction 35B | 69 / 84 |

Ficheros PDF, Excel, IFC y DXF (48 tareas nuevas, semilla 20261217):

| Tipo de fichero | Keystone AEC 27B | Qwen3.8-27B estandar | Keystone AEC 35B |
|---|---|---|---|
| PDF | 11 / 12 | 9 / 12 | 12 / 12 |
| Excel | 12 / 12 | 10 / 12 | 12 / 12 |
| IFC | 12 / 12 | 12 / 12 | 11 / 12 |
| DXF | 11 / 12 | 11 / 12 | 10 / 12 |
| Total | 46 / 48 | 42 / 48 | 45 / 48 |

Imagenes (42 tareas nuevas, semilla 20261218; medidas sobre el fichero estandar de Qwen3.8-27B con el mismo proyector de vision, no sobre esta build calibrada):

| Tarea | Keystone AEC 35B | Qwen3.8-27B |
|---|---|---|
| Conteo de simbolos | 1 / 6 | 5 / 6 |
| Zonas de grua | 0 / 6 | 4 / 6 |
| Planos, escaleras, planificacion de rutas | 0 / 18 | 0 / 18 |
| Otras tareas de imagen | 6 / 12 | 6 / 12 |
| Total imagenes | 7 / 42 | 15 / 42 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB de memoria GPU o unificada, segun la model card.
- Peso del fichero principal: 15,5 GB (IQ4_XS) mas 0,9 GB del proyector de vision F16; el repositorio completo ocupa 16,5 GB.
- GPU recomendadas: no se especifican modelos concretos; el requisito es disponer de unos 20 GB de VRAM o memoria unificada (por ejemplo, GPU de gama alta con 24 GB o sistemas Apple con memoria unificada suficiente).
- Cabe en GPU de consumo con 24 GB de VRAM o mas; no cabe en tarjetas de 16 GB o menos con el fichero IQ4_XS y el proyector cargados.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de `--jinja`, contexto de 32768 y entrada de imagenes con el proyector mmproj; runtime propio compatible con OpenAI; servidor MCP para Claude Desktop y Cursor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas expertas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 27B | 27,3 B densos | 32.768 | 72 / 72 finalizadas (84 pendientes) | Apache 2.0 | GGUF en Hugging Face |
| Keystone AEC 35B | no disponible | no disponible | 80 / 84 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-27B (base) | 27,3 B densos | no disponible | 80 / 84 | no disponible | Hugging Face |
| Flywheel construction 35B | 35 B | no disponible | 69 / 84 | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola ejecucion por configuracion sobre tareas sinteticas del benchmark propio de Constructelligence; no hay validacion de terceros.
- El runtime se ajusto sobre fallos propios de Keystone; los numeros con semilla nueva son los limpios.
- No se comparan modelos alojados; en el conjunto de tareas antiguo, los niveles pequenos alojados superaban al 35B en 5 a 7 puntos.
- Las tareas de imagen, especialmente la lectura de planos como imagen, siguen siendo debiles (0 de 18 en planos, escaleras y planificacion de rutas). Para cantidades de dibujo conviene entregar el DXF o IFC en lugar de una foto.
- La comparacion con el fichero estandar de Qwen3.8-27B (46/48 frente a 42/48) no es concluyente (p = 0.22) y ademas esta build es unos 1 GB mayor, por lo que la diferencia no puede atribuirse solo a la calibracion.
- Los resultados de imagen se midieron sobre el fichero estandar, no sobre esta build calibrada.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en cifras: el autor advierte explicitamente de que hay que verificar cualquier numero antes de usarlo en un proyecto real; no constituye asesoramiento de ingenieria, legal ni contractual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3.8-27B, cuyos terminos no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Keystone AEC 35B: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Pagina de resultados: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
