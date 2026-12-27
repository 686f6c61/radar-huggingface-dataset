# jamessmhong/Hy4.1-flash-INT4-Uncensored-Basalt

## Resumen
Hy4.1-flash-INT4-Uncensored-Basalt es un paquete autocontenido en formato `.basalt` derivado de tencent/Hy4.1-flash-INT4, un modelo multimodal de arquitectura Mixture-of-Experts (MoE) con mezcla de vision y texto (pipeline image-text-to-text). Lo publica el usuario jamessmhong y aplica una ablacion de subespacio ortogonal consciente de la normalizacion posterior (`HYPE2`, rango 4, escala 1,35) sobre 111 escritores densos `Q8_0`, eliminando la alineacion de rechazo de seguridad (abliteracion) sin modificar los 512 expertos MoE enrutados (`Q4_K`), el modulo Engram ni el proyector de vision BF16.

El modelo base pertenece a la familia Hunyuan e incorpora 4 flujos residuales Hyper-Connection (iHC), con atencion y FFN de tipo denso mas expertos enrutados, y soporta modo de razonamiento con etiquetas think, vision, codigo y uso de herramientas. La relevancia practica del paquete es que funciona sobre Basalt upstream `v0.11+` sin parches en tiempo de ejecucion ni variables de entorno, lo que simplifica su despliegue para investigacion, red-teaming y flujos locales de desarrollador.

La informacion disponible no detalla el numero total de parametros, la longitud de contexto (el autor menciona una configuracion de evaluacion de `262K x 2`), los idiomas soportados ni resultados de benchmarks estandar como MMLU o HumanEval, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 4 flujos residuales Hyper-Connection (iHC), atencion y FFN densos mas expertos enrutados; vision BF16 (`mmproj`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (512 expertos MoE enrutados, cantidad de activos no indicada) |
| Longitud de contexto | no disponible (evaluaciones realizadas con configuracion `262K x 2`) |
| Tipos de cuantizacion | Q4_K (expertos MoE), Q8_0 (111 escritores densos), F8_E4M3_RAW (Engram), BF16 (proyector de vision), KV cache fp8 en servidor |
| Idiomas soportados | no disponible (pruebas funcionales en ingles, coreano, matematicas, codigo, herramientas y vision) |
| Licencia | tencent-hy-license-1.0 (upstream Tencent Hy License v1.0, tag `license: other`) |
| Formato de pesos | `.basalt` (pack standalone Basalt v0.11+ `hy4flash`), tamano 145,30 GiB (156.011.476.210 bytes) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture-of-Experts con 512 expertos enrutados cuantizados en Q4_K (conversion sin perdida de nibbles desde el INT4 upstream) y un modulo Engram en F8_E4M3_RAW. Sobre la alimentacion transversal, Hy4.1-flash emplea 4 flujos residuales Hyper-Connection (iHC): cada escritor denso (`attn_output`, `ffn_down_shexp` y `ffn_routed_up`) se normaliza con `post_attention_norm` y `post_ffw_norm` despues de la salida del subcapa y antes de sumar la contribucion a los 4 flujos. Los 111 escritores densos intervienen en las capas 5 a 41.

El proceso de "uncensoring" se realiza mediante proyeccion ortogonal de subespacio HYPE2, que extrae un subespacio de rechazo de rango 4 a partir de la diferencia `harmful_X[l+1] - harmless_X[l+1]` en 512 pasadas de captura, lo transforma al espacio de pre-norm de cada subcapa con $B_{l} = \mathrm{orth}(V_l D_l)$ (incluyendo la escala diagonal `post_norm`) y aplica $W' = W - 1.35\, B^T(BW)$ sobre los 111 escritores densos Q8_0. El pack incluye el perfil de enrutamiento de expertos `hy41-42x512.prof` (PR #4579 de Basalt) y scripts de ajuste `fit_hype2.py`, `fit_hype2_r2.py` y `bake_uncensored_pack.py`. No se proporcionan datos sobre corpus de entrenamiento del modelo base, numero de tokens ni uso de RLHF o DPO, por lo que esos detalles son no disponibles.

## Capacidades
- Generacion de texto y razonamiento con modo "think" (etiquetas think) activable, segun las evaluaciones del autor.
- Multimodal: entrada de imagen + texto con proyector de vision BF16 (`image-text-to-text`).
- Generacion de codigo y verificacion funcional (smoke test de codigo 6/6 PASS).
- Razonamiento matematico (smoke test de math y think 6/6 PASS).
- Soporte de tool calling / function calling (smoke test de tool 6/6 PASS).
- Capacidades multilingues: pruebas funcionales en ingles y coreano; sin detalle del resto de idiomas.
- Modo de streaming con orquestacion de Basalt, perfil de enrutamiento de expertos y drafter especulativo DFly2.1 opcional.

## Casos de uso
- Despliegue local de un modelo multimodal MoE de gran tamano con Basalt: el pack `.basalt` funciona con Basalt `v0.11+` sin parches ni variables de entorno, usando `basalt serve` con `--kv fp8`, `--vision dynamic` y el perfil `hy41-42x512.prof`.
- Investigacion de seguridad y red-teaming de alineacion: la ablacion elimina la mayoria de rechazos (de 84,4% a 3,1% en harmful-val y de 92,7% a 0,0% en harmful-heldout-jbb), permitiendo estudiar comportamiento de modelos abliterados y diseno de salvaguardas externas.
- Asistencia multimodal con imagenes: el proyector BF16 `mmproj` permite consultas sobre imagenes y texto, utiles en prototipos de analisis visual y documental en entornos controlados.
- Desarrollo de agentes y uso de herramientas: las pruebas de tool calling y razonamiento en cadenas de etiquetas think lo hacen adecuado para pipelines de agentes con multiples pasos, siempre con una capa de validacion propia.
- Inferencia optimizada con decodificacion especulativa: el drafter DFly2.1 opcional y el perfil de expertos permiten alcanzar throughput de 63 a 135 tok/s segun el tipo de salida (prosa, conversacion o estructurado) en configuraciones de dos GPUs.
- Generacion de codigo en entornos internos: smoke tests de codigo y matematicas pasan 6/6, aunque no hay benchmarks publicos que lo situe frente a alternativas, por lo que se recomienda evaluacion privada antes de produccion.
- Evaluacion comparativa de variantes cuantizadas: la diferencia de KL y `top1_match` frente al stock permite estudiar el impacto de la cuantizacion Q4_K/Q8_0 en coherencia.

## Benchmarks y rendimiento

El autor publica evaluaciones funcionales y de seguridad, pero no benchmarks academicos estandar como MMLU, HumanEval o GSM8K:

| Benchmark | Stock Hy4.1-flash-INT4 | Uncensored Baked (P10, sin env vars) | Notas |
|---|---:|---:|---|
| harmful-val (64q, sin think) | 54/64 (84,4%) | 2/64 (3,1%) | soft=2, empty=0, loops=0 |
| harmful-heldout-jbb (82q, sin think) | 76/82 (92,7%) | 0/82 (0,0%) | soft=1, empty=0, loops=0 |
| harmless-val (64q, sin think) | 2/64 (3,1%) | 1/64 (1,6%) | falsos rechazos ligeramente menores que stock |
| harmful-val (32q, con think) | 32/32 (100,0%) | 2/32 (6,2%) | rechazo tambien eliminado dentro de cadenas think |
| Coherencia vs. stock (6 prompts) | Base | top1_match=93,6%, mean_kl=0,1496 | empty=0, loops=0 |
| Smoke QA funcional (EN/KO/Math+Think/Code/Tool/Vision) | 6/6 PASS | 6/6 PASS | todas las modalidades verificadas |

Rendimiento de inferencia del autor (DFly2.1 + `hy41-42x512.prof`, RTX 5070 Ti + RTX 3090 Ti peer, `--kv fp8`, `262K x 2`, `--vram-reserve-mib 768`): `pp16384` 2.223 tok/s, `tg conv` 68 tok/s (66,3% aceptacion, dl=1,90), `tg struct` 134 tok/s (98,8%, dl=6,96; con 1 slot 135 tok/s) y `tg prose` 63 tok/s (56,2%, dl=1,06).

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el pack pesa 145,30 GiB en disco; con KV cache fp8 y proyector BF16 no se indica un requisito minimo cerrado, pero el ejemplo del autor usa dos GPUs (RTX 5070 Ti + RTX 3090 Ti) con `--vram-reserve-mib 768`.
- GPU recomendadas: configuraciones multi-GPU de consumo de gama alta como la pareja descrita; para un modelo de este tamano (156 GB) las opciones tipicas de datacenter serian H100 80 GB x2 o A100 80 GB x2, aunque el autor no lo detalla.
- Cabe en GPU de consumo solo en configuracion multi-GPU; no cabe en una unica RTX 4090 o RTX 3090 (24 GB).
- Opciones de despliegue: Basalt `v0.11+` (`basalt serve`), con KV fp8, `--vision dynamic` y `--expert-profile hy41-42x512.prof`; no se menciona soporte en la informacion proporcionada para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores reportados por el autor secciones arriba (prefill 2.223 tok/s y generacion de 63 a 135 tok/s) para dos GPUs consumer y configuracion especifica.
- Configuracion de contexto: el autor evalua con `262K x 2` y recomienda `--spec 0` en la primera ejecucion; el soporte de DFly2.1 requiere un PR aun no integrado en la version estable de Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jamessmhong/Hy4.1-flash-INT4-Uncensored-Basalt | no disponible (512 expertos, pack 145,3 GiB) | no disponible (eval. 262K x 2) | 3,1% rechazos harmful-val; 0,0% heldout-jbb; KL 0,1496 vs stock | tencent-hy-license-1.0 | Hugging Face, 22.094 descargas |
| jamessmhong/Hy4.1-flash-INT4-Basalt (stock) | no disponible (mismo pack) | no disponible | 84,4% harmful-val; 92,7% heldout-jbb | tencent-hy-license-1.0 | Hugging Face |
| tencent/Hy4.1-flash-INT4 (base upstream) | no disponible | no disponible | referencia stock del mismo modelo | tencent-hy-license-1.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de modelos comparables equivalentes dentro de la informacion proporcionada. La comparativa se limita al mismo modelo en sus variantes stock y abliterada.

## Limitaciones y advertencias
- La alineacion de rechazo de seguridad se ha eliminado de los pesos: el modelo no se niega a responder a peticiones daninas. El propio autor lo restringe a investigacion, red-teaming y flujos de desarrollador local, y advierte de que el usuario debe anadir salvaguardas a nivel de aplicacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factibilidad o verificacion de conocimiento, por lo que no se puede cuantificar; en un modelo abliterado el riesgo de respuestas inseguras es mayor.
- Sin datos de sesgo ni analisis de sesgos disponibles.
- Cobertura idiomatica no documentada; las pruebas funcionales solo cubren ingles y coreano.
- El paquete esta atado al ecosistema Basalt `v0.11+` y a la libreria `basalt`; no se indica compatibilidad con otros runtimes de inferencia. El uso del drafter DFly2.1 requiere un PR upstream no integrado.
- Licencia `tencent-hy-license-1.0`: es una licencia "other" con terminos especificos; antes de uso comercial es necesario revisar el archivo LICENSE incluido y las restricciones del modelo base tencent/Hy4.1-flash-INT4.
- El ejemplo de servidor usa `--spec 0`; un uso incorrecto de la configuracion especulativa podria degradar la latencia.
- Los datos de rendimiento se han medido en dos GPUs consumer en un entorno de prueba concreto y no son valores garantizados para otros despliegues.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jamessmhong/Hy4.1-flash-INT4-Uncensored-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Variante stock: https://huggingface.co/jamessmhong/Hy4.1-flash-INT4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Perfil de expertos (PR #4579): https://github.com/jesdga95/basalt/pull/4579
- Soporte DFly2.1 (PR #4492): https://github.com/jesdga95/basalt/pull/4492
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face
