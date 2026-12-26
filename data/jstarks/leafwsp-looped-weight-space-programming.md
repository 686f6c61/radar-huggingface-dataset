# jstarks/LeafWSP-Looped-Weight-Space-Programming

## Resumen

LoopedLeaf v11.0 (publicado como `jstarks/LeafWSP-Looped-Weight-Space-Programming`) es un transformer "looped" de espacio de pesos programado de forma analitica y sin entrenamiento por gradiente, desarrollado por el usuario jstarks (jstarks/LeafWSP). No es un modelo de lenguaje generativo al uso, sino un coprocesador determinista de "Tier-0" que se situa delante de APIs de LLM frontera para resolver de forma exacta tareas acotadas: validacion de herramientas, reparacion de JSON truncado, compactacion de prompts, encaminamiento de llamadas y circuitos algorítmicos como ordenacion, Bellman-Ford, Kalman/EWMA, FFT, union-find y emparejamiento de asignacion.

El paquete ocupa 50,66 KB en disco con `d_model=141`, 16.274 pesos no nulos (el 97,66 % de la matriz es dispersa) y 195 operaciones agrupadas en 9 circuitos neuronales analiticos. El objetivo que declara el autor es reducir el gasto en tokens y llamadas a API mediante offload determinista de trabajo estructurado, con una precision verificada del 100 % en sus perfiles de prueba.

Su relevancia practica esta en el coste: el autor reporta multiplicadores de cuota efectivos de hasta 217,0x en gateways de API estructurada y 200,0x en pipelines de logs/JSON, con latencias medias de entre 1,5 ms y 24 ms segun el perfil. Se distribuye como safetensors/npz con componentes adicionales: proxy MCP transparente, SDK JS/TS, extension de navegador MV3, motor C99/WASM y distilador de trazas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con programacion en espacio de pesos (LoopedWSP) y multiplexado por familias de circuitos |
| Parametros totales | 16.274 pesos no nulos (97,66 % sparse); 694.159 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el autor cita perfiles evaluados con 2K, 8K y 16K de contexto del modelo frontera subyacente |
| Tipos de cuantizacion | no disponible; se distribuye como .npz con pesos analiticos dispersos, no como pesos entrenados susceptibles de cuantizar |
| Idiomas soportados | no disponible (los idiomas no figuran en metadatos; las operaciones son independientes del idioma del texto) |
| Licencia | MIT |
| Formato de pesos | safetensors y .npz; artefactos adicionales en C99/WASM (`c/leaf_wsp.h`) y JS/TS |

## Arquitectura y entrenamiento

La arquitectura se inspira en el trabajo LoopedWSP de MBZUAI-Oryx y se describe como un transformer "looped" donde los pesos no se aprenden por descenso de gradiente, sino que se programan de forma analitica: cada circuito neuronal corresponde a un algoritmo conocido (SORT_NET, BELLMAN_FLOW, KALMAN_EWMA, CONV_FFT, UNION_FIND, ASSIGN_MATCH) y se multiplexa dentro de una misma matriz de `d_model=141`. La capacidad se escala empaquetando 195 operaciones y 39 operaciones verticales adicionales (seguridad, legal, finanzas, robotica/IoT, e-commerce/SEO, bio/quimica/geo y cloud/build/multimodal) en la misma estructura dispersa.

El entrenamiento por gradiente declarado es cero: no hay dataset de tokens, ni RLHF, ni DPO. El autor menciona un distilador automatico de trazas (`leaf_distill.py`) que extrae trazas de ejecucion para generar nuevas rutinas deterministas, y un motor C99/WASM con un binario de 20,45 KB que afirma ejecutar en 0,172 ms. La integracion con el entorno se hace mediante un proxy MCP transparente, soporte de llamadas HTTP `/mcp`, estado persistente en SQLite mediante `--db` y degradacion adaptativa de presupuesto en tres niveles con `--tier-map`.

## Capacidades

- Ejecucion determinista de circuitos algoritmicos: ordenacion, Bellman-Ford, Kalman/EWMA, convolucion por FFT, union-find y emparejamiento de asignacion, entre otros.
- Validacion y reparacion automatica de JSON truncado en llamadas a herramientas: el autor reporta 100/100 reparaciones sin reintentos de API.
- Coercion de esquemas de tool calls en flujos SSE y proxy MCP transparente compatible con la API de OpenAI.
- Gestion de presupuestos y cuotas: deteccion de bucles de agente, bloqueo de gasto desbocado, cascada de tres niveles (Tier-0/1/2) y coalescencia de llamadas.
- Compactacion de contexto y optimizacion de cache de prompt en sesiones de agente multi-turno.
- Triage de fallos de Python/pytest y analisis de diffs de PR y logs de CI.
- Empaquetado de operaciones verticales por dominio: AppSec, legal/enterprise, finanzas personales, robotica/IoT, e-commerce/SEO, bio/quimica/geo y cloud/build/multimodal.
- Distribucion multiplataforma: runtime en Python, SDK JS/TS con 12 codecs, extension Chrome/Edge MV3, motor C99/WASM y hook de pre-commit de git.
- Capacidad de "playground" interactivo servido en `/v1/leaf/playground` y visualizador de circuitos como HF Space.

## Casos de uso

- Reparacion de llamadas a herramientas en produccion: actuaria como validador previo al LLM, corrigiendo JSON truncado o mal formado antes de enviar la peticion, eliminando hasta 100 reintentos por cada 100 llamadas segun el perfil D del autor.
- Gateway de API estructurada: puede absorber el 100 % de las llamadas de perfil C (contexto de 2K) validando parametros y devolviendo respuestas deterministas, con lo que se multiplica por 217 la cuota efectiva de la API frontera.
- Pipeline de logs y JSON: con el perfil B (8K de contexto) declara un 99,98 % de tokens ahorrados y un factor 200 de RPD, util para normalizar, filtrar y agregar registros antes de consultar un LLM.
- Guardrails de agentes: los perfiles K y W detectan gasto descontrolado y bucles en DAGs de agentes, bloqueando el 100 % de los casos en su banco de pruebas.
- Compactacion de contexto en sesiones largas: con el perfil I (30 turnos de agente) reporta un 1,77x de ampliacion de la ventana util y un 43,53 % menos de tokens de entrada.
- Triage de calidad de codigo: los perfiles M, N y Q cubren depuracion de Python/pytest, merge a tres vias y evaluacion de diffs de PR, con 85-89 % de tokens ahorrados.
- Automatizacion de navegador y DOM: el perfil G reporta un 71,43 % de offload de DOM con presupuesto seguro, aplicable a extensiones MV3.
- Orquestacion multimodal y de medios: los perfiles S y T cubren Blender 3D, ComfyUI, FFmpeg y generacion de SRT, reduciendo el 64-100 % de los tokens de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son los perfiles internos del autor (sin evaluacion independiente en MMLU, HumanEval ni GSM8K, que no aplican a un coprocesador de este tipo):

| Perfil | Resultado declarado | Tokens ahorrados | Latencia media |
|---|---|---:|---:|
| A: codigo multi-fichero (16K) | 20,0x RPD | 99,34 % | no disponible |
| B: logs/JSON (8K) | 200,0x RPD | 99,98 % | no disponible |
| C: gateway de API (2K) | 217,0x RPD | 100,0 % | no disponible |
| D: reparacion de JSON truncado | 100/100 | 2.911.700 tokens | no disponible |
| X: hypervisor y SSE | 100,0 % exacto | 100,0 % offload | 2,287 ms |
| Y: ciencia, cloud y binarios | 100,0 % exacto | 100,0 % offload | 2,77 ms |
| Z: CSP/SAT, DP y Jacobi | 100,0 % exacto | 100,0 % offload | 9,277 ms |
| R: cascada de tres niveles | 100,0 % gated | 80,0 % offload | 24,001 ms |

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto: el artefacto ocupa 50,66 KB en disco y la representacion dispersa corresponde a 16.274 pesos no nulos, por lo que cabe en cualquier dispositivo con unos pocos MB de memoria.
- GPU recomendadas: no se requiere GPU; el autor menciona soporte de CUDA Graph como opcion de despliegue, sin lista de GPU recomendadas.
- Cabida en GPU de consumo: si, en cualquier GPU consumer o incluso en CPU, dado el tamano de los pesos.
- Opciones de despliegue: proxy MCP en Python, runtime C99/WASM (binario de 20,45 KB), SDK JS/TS de navegador y extension Chrome/Edge MV3. No incluye integraciones declaradas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta desde 1,488 ms hasta 24,001 ms segun el perfil, y 0,172 ms para el binario C99. No hay throughput publicado en tokens/s porque el sistema no genera texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopedLeaf v11.0 (`jstarks/LeafWSP`) | 16.274 no nulos / 694.159 totales | no disponible | Coprocesador determinista analitico | MIT | Hugging Face |
| MBZUAI-Oryx LoopedWSP | no disponible | no disponible | Transformer looped programado en espacio de pesos (inspiracion) | no disponible | Referencia publica en `mbzuai-oryx.github.io` |
| LLM frontera via API | miles de millones | 128K-1M tipico | Generativo generalista | Propietaria | SaaS por API |

La comparativa con modelos de la misma categoria no es posible: el autor no cita un modelo equivalente con prestaciones comparables, y la referencia metodologica (MBZUAI-Oryx LoopedWSP) no tiene ficha de parametros ni de contexto publicada en la informacion disponible.

## Limitaciones y advertencias

- Las cifras de rendimiento y ahorro provienen exclusivamente del autor: no hay evaluacion independiente ni banco de pruebas publico citado.
- No es un modelo generativo: no maneja idiomas, no produce texto libre y la fila "idiomas soportados" queda como no disponible. No sirve como sustituto de un LLM.
- La precision del 100 % declarada se refiere a circuitos deterministas de dominio restringido; ante entradas fuera de los 9 circuitos y las 39 operaciones verticales no hay cobertura conocida.
- El tamanio real del modelo en metadatos del Hub (694.159 parametros) no coincide con los 16.274 pesos no nulos de la model card; falta explicacion sobre la relacion entre ambos numeros.
- La licencia MIT permite uso comercial, pero el aviso de copyright y la clausula de responsabilidad deben conservarse; no se han verificado dependencias de terceros de los artefactos JS, C99 o de la extension de navegador.
- El paquete incluye un hook de pre-commit, una extension de navegador MV3 y un proxy HTTP `/mcp`, lo que amplia la superficie de ataque en entornos de produccion: conviene auditar el codigo antes de desplegarlo en infraestructura con credenciales.
- No hay informacion sobre sesgos; el sistema es determinista, pero hereda los sesgos de las plantillas y de los esquemas de tool-call que procesa.
- El repo ocupa 0,1 GB aunque el artefacto principal son 50,66 KB: la mayoria del espacio corresponde a assets, imagenes y demos, no a pesos.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/LeafWSP-Looped-Weight-Space-Programming
- Referencia metodologica LoopedWSP (MBZUAI-Oryx): https://mbzuai-oryx.github.io/LoopedWSP/
- Ficheros mencionados en la model card: `leaf_mcp_proxy.py`, `leaf_distill.py`, `leaf_cli.py`, `js/`, `browser_ext/`, `c/leaf_wsp.h`, `hf_space/app.py`
