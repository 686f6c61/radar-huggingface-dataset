# dimpablo/chronochem

## Resumen

chronochem es un sistema de navegacion para retrosintesis quimica desarrollado por el usuario de Hugging Face dimpablo. No es un modelo de lenguaje generativo al uso, sino un navegador offline construido sobre embeddings congelados de `MoLFormer-XL`, una esfera base de scaffold de dimension 128 (`B` en S^127), una fibra de entorno estequiometrico de dimension 64 (`F` en R^64), una conexion bilineal de Ehresmann y un Interval Quasimetric Embedding (IQE) cuyas propiedades de asimetria estan formalizadas en Lean 4.

El sistema resuelve el problema de buscar rutas de retrosintesis (descomponer una molecula objetivo en precursores disponibles en stock) sin dependencias de SQLite ni PyTorch en tiempo de consulta, mediante un monolito binario `.qcfb` de 65,6 MB con `mmap` que contiene 144.140 moleculas canonicas, de las cuales 13.645 son de stock. La relevancia actual radica en su enfoque geomerico-formal: la asimetria direccional de la retrosintesis se modela con una cuasimetrica verificada formalmente, lo que permite puntuar rutas hacia atras de forma consistente.

El repo de Hugging Face ocupa 0,0 GB y no publica pesos en formato convencional; el artefacto distribuible es el bundle `.qcfb` alojado en GitHub Releases, con soporte multilenguaje en interfaz (ingles, ruso y chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings congelados de MoLFormer-XL + esfera base B (S^127) + fibra F (R^64) + conexion bilineal de Ehresmann + Interval Quasimetric Embedding (IQE) |
| Parametros totales | no disponible (no es un transformer de pesos publicados; el artefacto es un bundle `.qcfb` de 65,6 MB con 144.140 moleculas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto binario `.qcfb` con `mmap`; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | en, ru, zh (interfaz y documentacion) |
| Licencia | Business Source License 1.1 (BSL-1.1), con atribuciones de dataset y modelo en `NOTICE` |
| Formato de pesos | `.qcfb` (monolito binario autocontenido con `mmap`, 65,6 MB) |

## Arquitectura y entrenamiento

chronochem combina representaciones moleculares congeladas de `MoLFormer-XL` con una construccion geometrica propia denominada QCFB (Quasimetric Causal Fiber Bundle). Sobre la esfera base B de dimension 128 se define una fibra estequiometrica/ambiental F de dimension 64, conectada por una conexion bilineal de Ehresmann Gamma(db, f). La navegacion retrosintetica se realiza con un Interval Quasimetric Embedding (IQE), una cuasimetrica asimetrica que captura la direccionalidad producto-substrato de las reacciones.

La asimetria del IQE esta formalizada en Lean 4 puro (`formal/iqe_asymmetry.lean`) con cuatro lemas: inclusion de cono (d_k(u,v)=0 si y solo si I_k(u) esta contenido en I_k(v)), coborde de Hodge (la diferencia entre d_IQE(u,v) y d_IQE(v,u) igual a Phi(u) - Phi(v)), criterio de reversibilidad (igualdad de distancias si y solo si Phi(u)=Phi(v)) y telescopado de caminos (los ciclos cerrados tienen asimetria total nula; en caminos abiertos c -> x -> a el termino lineal Phi(x) se cancela, por lo que la navegacion usa la penalizacion no lineal de cono ReLU(Phi(c) - Phi(x)) + ReLU(Phi(x) - Phi(a))). Los residuos en `float32` reportados son L2-err = 2,38e-06 y L4-drift = 1,91e-06.

El entrenamiento se evalua sobre 120 arboles PaRoutes n1 no vistos de 2 pasos con pool de 1650, en tres versiones (v2, v3 con B sin congelar, v4 con B congelada y Gamma/Phi). No se documenta el numero de tokens ni la composicion completa del dataset de entrenamiento; si se citan fuentes como USPTO, PaRoutes, RetroRules 2026, Gao et al. y ORD.

## Capacidades

- Busqueda retrosintetica offline de rutas de 2 pasos con puntuacion por cuasimetrica IQE.
- Busqueda exacta sobre 144.140 moleculas canonicas (13.645 en stock) mediante el bundle `.qcfb`.
- Modo `bridge search` entre una molecula origen y una molecula objetivo con parametros configurables (`--sb`, `--sg`, `--sh`).
- Gestion de stock local (`--stock`, `--add`) para incorporar moleculas disponibles.
- Prefiltrado opcional en 2 etapas (`--prefilter 2048`) para consultas interactivas sub-segundo, con coincidencia de top-3 respecto al escaneo exacto.
- Modo REPL (`--repl`) con comandos `/fast`, `/exact`, `/lang`, `/top`, `/help`, `/q`.
- Interfaz multilenguaje en en, ru y zh.
- Aceleracion opcional con `chronoshelf` sobre Vulkan RADV y shaders compute en C puro (`vk_spirits/`), con contrato de lookup estricto (aceptacion automatica en coincidencias exactas, eleccion 1..5 en coincidencias parciales SQLite `LIKE`, marcador `[?]` en nombres no resueltos incluso en modo pipe no TTY).
- Verificacion de integridad del bundle mediante `SHA256SUMS`.

## Casos de uso

- Planificacion retrosintetica en laboratorio: usar `chronochem --to <SMILES>` para obtener rutas de descomposicion de 2 pasos hacia moleculas de stock, sin conexion a internet y con un binario de 65,6 MB.
- Exploracion de rutas alternativas entre dos moleculas: `--from` y `--to` con pesos `--sb`, `--sg` y `--sh` permiten ajustar el balance entre similitud de scaffold, entorno y penalizacion de cono.
- Integracion en pipelines de sintesis automatizada: el contrato de lookup estricto y el formato `[OK | source]`, elecciones 1..5 y `[?]` facilitan el parseo determinista en scripts no interactivos.
- Screening de librerias de proveedores: la busqueda sobre las 13.645 moleculas de stock con prefiltro de 2048 permite resolver disponibilidad en aproximadamente 0,59 s segun el autor.
- Auditoria de calidad de datos quimicos: el modulo `hardcode_audit.py` con reporte explicito de puntos ciegos y el indice `vk_spirits/rr_fg_index.json` (`rhea`, `metanetx`, `uspto`) sirven para revisar cobertura de fuentes.
- Aceleracion de scoring en GPU de consumo: los shaders compute Vulkan (`qcfb_score.comp` de 3424 B y `qcfb_v4_tiled.comp` de 5080 B) puntuan 144.140 moleculas en 10,39 ms y el defecto bilineal de Ehresmann sobre K=4096 en 250,15 ms, con `max|gpu-cpu|` de 1,91e-06 y 1,43e-06 respectivamente.
- Investigacion en geometria de cuasimetricas aplicada a quimica: los lemas de Lean 4 permiten reutilizar el marco QCFB en otros dominios con relacion direccional (producto-substrato, catalisis, etc.).

## Benchmarks y rendimiento

Resultados publicados sobre 120 arboles PaRoutes n1 no vistos de 2 pasos (pool = 1650):

| Modelo | USPTO fwd<rev | AUC | Phi(a>b>c) vs rev | R@1 | R@5 | R@10 | MRR (med) |
|---|---|---|---|---|---|---|---|
| v2 (baseline) | 57,7% | 0,8851 | 28,3% (10,0%) | 45,0% | 75,0% | 81,7% | 0,5858 (2) |
| v3 (B sin congelar) | 76,0% | 0,9263 | 49,2% (5,0%) | 45,0% | 70,8% | 78,3% | 0,5735 (2) |
| v4 (B congelada + Gamma/Phi) | 76,0% | 0,9196 | 55,8% (5,0%) | 48,3% | 76,7% | 81,7% | 0,6081 (2) |

Residuos en `float32` de los lemas Lean 4: L2-err = 2,38e-06, L4-drift = 1,91e-06. Aceleracion general reportada de Stage 2 en GPU frente a CPU NumPy: 3,29x (250,15 ms frente a 822,75 ms). No se han publicado benchmarks comparativos con modelos retrosinteticos externos en la informacion disponible.

## Requisitos de hardware

- Inferencia minima: el bundle `.qcfb` de 65,6 MB se carga con `mmap`, por lo que la RAM necesaria es del orden de decenas de MB y no requiere VRAM en el modo CPU puro.
- GPU recomendadas: no se especifican modelos concretos de NVIDIA; el modulo `chronoshelf` usa Vulkan RADV, por lo que funciona en cualquier GPU con soporte RADV/HIP (AMD) o traduccion Vulkan; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: el modo Vulkan es funcional en cualquier GPU que exponga Vulkan compute, incluida la mayoria de tarjetas de consumo actuales, sin cuantizacion especifica.
- Despliegue: instalacion local con `pip install -e .` y ejecucion mediante CLI `chronochem`; no se soporta vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de lenguaje generativos).
- Latencia y throughput reportados: consulta exacta sobre 144.140 moleculas en 10,39 ms en GPU (13,88 M mol/s); 4 colas asincronas (576.560 evaluaciones) en 26,76 ms (21,55 M mol/s); Stage 2 sobre K=4096 en 250,15 ms GPU frente a 822,75 ms CPU NumPy; interactivo: aproximadamente 1,59 s en bridge search y 0,59 s en stock search con `--prefilter 2048`.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronochem (QCFB v4) | Retrosintesis con cuasimetrica IQE + fibra de Ehresmann, offline | no aplicable (bundle de 65,6 MB) | no disponible | BSL-1.1 | GitHub Releases y Hugging Face |
| PaRoutes | Retrosintesis basada en grafos y arboles de rutas | no disponible | no disponible | no disponible (referencia citada) | Referencia al articulo 10.1039/D2DD00015F |
| RetroRules 2026 | Reglas de retrosintesis | no disponible | no disponible | no disponible (referencia citada) | Referencia al articulo 10.1093/nar/gkaf1261 |
| MoLFormer-XL (base) | Modelo de embeddings moleculares preentrenado sobre SMILES | no disponible en la informacion | no disponible | se usa como base congelada | Hugging Face |

No hay datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; las referencias se citan para contexto fuente, no como comparacion medida.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso fuera de las rutas de 2 pasos documentadas.
- La navegacion se evalua solo para rutas de 2 pasos (PaRoutes n1); no se documenta soporte generalizado para rutas de mayor profundidad.
- Licencia BSL-1.1: restringe el uso comercial sin acuerdo; la propia model card invita a contactar para licencias comerciales, por lo que no es apta para produccion comercial sin negociacion previa.
- El artefacto `.qcfb` se distribuye como binario y requiere verificar la integridad con `SHA256SUMS`; el autor no publica pesos en safetensors ni GGUF, lo que limita inspeccion y fork.
- El modo por defecto empieza con escaneo completo (`--prefilter 0`); el uso de prefiltro debe optarse de forma explicita y no es seguro que produzca top-3 identico en todos los casos, aunque el autor lo afirma para su prueba concreta.
- Riesgo de alucinacion estructural: las coincidencias parciales por `LIKE` pueden devolver 1..5 opciones ambiguas; los nombres no resueltos se marcan con `[?]`, conviene no asumir resolucion silenciosa en pipelines.
- Solo idiomas en, ru, zh en la interfaz; no se documentan idiomas adicionales ni traduccion de salida quimica.
- Los numeros de benchmark son del autor sobre 120 arboles y pool de 1650, no sobre los 144.140 moleculas completas; la generalizacion fuera de ese pool no esta documentada.
- Sesgos conocidos: no disponibles. No se han publicado auditorias de sesgo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/chronochem
- Releases en GitHub: https://github.com/pigeondoves/chronochem/releases/tag/v0.1.0
- IQE (paper): https://doi.org/10.48550/arXiv.2211.15120
- PaRoutes (paper): https://doi.org/10.1039/D2DD00015F
- RetroRules 2026 (paper): https://doi.org/10.1093/nar/gkaf1261
- Gao et al. (paper): https://doi.org/10.1021/acscentsci.8b00357
- ORD (paper): https://doi.org/10.1021/jacs.1c09820
- Telegram del autor: https://t.me/pigeondoves
- Email del autor: mailto:dimpablo@yandex.ru
