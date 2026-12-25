# campong/PASADHI-v1-0.25B-MatrixFlds3D

## Resumen

PASADHI-v1-0.25B-MatrixFlds3D es un proyecto de arquitectura de modelos ligeros desarrollado por Campong Innovation Co., Ltd. (Tailandia) que propone una variante híbrida de transformer GQA combinada con un campo matricial separable de 60x60x60, pensada para ejecutar IA local en mallas de ordenadores de oficina heterogeneos y antiguos. Su propuesta técnica se apoya en kernels de computo bit-packed en C++20/Python que operan sobre cubos base-60 de 216.000 bits (3.375 x uint64 exactos), con aritmetica determinista verificable, seleccion constante de claves RSA-2048 (branchmask) y enrutado/classification con ternario balanceado bit-sliced.

El punto critico para cualquier evaluador es que el repositorio no contiene pesos generativos entrenados: la model card declara explicitamente `weights: null` e `installable: false`. Lo que si existe son los kernels verificados, la especificacion de arquitectura (objetivo de 251.131.320 parametros, 16 capas, hidden size 1080, vocabulario 46.080) y un artefacto entrenado de primera parte, el PASADHI Expert Router 0.1.0, con 16.392 parametros y 82,5 % de exactitud en held-out. Los flujos de chat local del ecosistema PASADHI Work / PASADHI CLI se ejecutan delegando en modelos Ollama locales sobre transporte post-cuantico (TLS 1.3 + X25519MLKEM768 + mTLS).

Es relevante ahora por dos motivos: por un lado, documenta un intento serio de cuantizacion ternaria agresiva (12,47 KB frente a 112 KB de un baseline Float32) con metricas medidas y sin cherry-picking; por otro, sirve como caso de estudio de como distinguir una especificacion de arquitectura de un modelo realmente desplegable, algo frecuente en repositorios recientes de IA local y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid GQA decoder + separable 60x60x60 Matrix Field |
| Parametros totales | 251.131.320 (objetivo de diseno); pesos generativos: no disponibles (`weights: null`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario QAT (Trit2b) en MLP, INT8 en atencion, BF16 en embeddings (perfil "Hybrid L4", 178,7 MiB); mencion de cuantizacion ternaria |
| Idiomas soportados | en, zh, hi, es, fr, ar, bn, ru, pt, ur, th, ja, ko, sr (14 idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no publica checkpoints; el proyecto se distribuye como fuente C++20/Python y spec) |

Datos adicionales de arquitectura declarados: 16 capas, hidden size 1080 (18x60), intermediate 2880 (48x60), 18 cabezas Q / 6 KV con head_dim 60, vocabulario objetivo 46.080 (768x60). La variante baseline densa 1D GQA (sin Matrix Field) tendria 18 capas, hidden 1024/2816, 16 Q / 4 KV y 250.041.344 parametros.

## Arquitectura y entrenamiento

La arquitectura propuesta combina un decoder transformer con atencion agrupada (GQA) y un campo matricial separable de dimensiones 60x60x60. Cada cubo representa 216.000 bits, equivalentes exactos a 3.375 valores uint64, lo que permite aritmetica determinista y verificable bit a bit. Sobre esa representacion se implementan operaciones constant-time (seleccion de escalera RSA-2048 mediante branchmask, con 105 claves por cubo) y clasificacion bit-sliced con ternario balanceado. El perfil de memoria "Hybrid L4" mezcla embeddings en BF16, atencion en INT8 y MLP en ternario de 2 bits, con una huella estimada de 178,7 MiB.

No hay informacion sobre datos de entrenamiento del modelo generativo: la model card indica que el pretraining de fase 2 (objetivo de ~5.000 millones de tokens) esta pendiente. Lo que si se ha entrenado es el enrutador de expertos (122 ejemplos de entrenamiento, 40 de held-out, 8 etiquetas de experto, 16.392 parametros). En la parte de kernels, se documentan resultados medidos sobre Windows 11 con Docker Engine 29.8.2, compilados con `-O3 -mavx2 -mpopcnt`: `1 + 1 = 2` sobre 216.000 slots en 0,486 ms por cubo (2,25 ns/slot, 100 % exacto); seleccion constant-time de escalera RSA-2048 en 0,0427 ms (frente a 0,0397 ms del baseline con ramas); cubo de 10.500 claves RSA-2048 en 0,1682 ms (62,44 millones de claves/s). En ML-KEM se reporta `mod 3329` acotado en 1,571 ms y un limite honesto de 0/300 en LWE ruidoso 4x4 con error en [-5, 5].

El transporte se apoya en TLS 1.3 con X25519MLKEM768, mTLS, listas de permitidos basadas en rol y memoria de chat cifrada solo en RAM.

## Capacidades

- Kernels de computo deterministas sobre cubos base-60 de 216.000 bits, con verificacion aritmetica exacta.
- Seleccion constant-time de claves RSA-2048 (branchmask, 105 claves por cubo) y generacion de cubos de claves a 62,44 millones de claves/s.
- Clasificacion y enrutado en ternario balanceado bit-sliced, con un enrutador de 8 expertos entrenado (82,5 % de exactitud en held-out, 1,319 ms de latencia mediana en caliente y 2,230 ms p95).
- Cobertura multilingue declarada en 14 idiomas con 14 alfabetos distintos (en, zh, hi, es, fr, ar, bn, ru, pt, ur, th, ja, ko, sr); el componente entrenado de enrutado alcanza 76,79 % de exactitud en 14 idiomas y 62,50 % en prediccion de siguiente contexto sobre 56 ejemplos held-out disjuntos.
- Transporte post-cuantico (TLS 1.3 + X25519MLKEM768 + mTLS), listas de permitidos por rol y memoria cifrada en RAM.
- Integracion con Ollama para los flujos de chat local de PASADHI Work y PASADHI CLI; el modelo publicado no genera texto por si mismo.
- No se declara soporte de tool calling, function calling, agentes multi-paso ni vision.

## Casos de uso

- Verificacion criptografica determinista: los kernels base-60 permiten comprobar operaciones RSA-2048 en tiempo constante (0,0427 ms por seleccion de escalera) y validar resultados bit a bit, util en pipelines donde la reproducibilidad exacta es requisito.
- Generacion masiva de cubos de claves RSA-2048: a 62,44 millones de claves/s por nucleo con AVX2, el componente es adecuado para pruebas de carga o simulacion de infraestructura de clave publica, no para produccion real de claves sin auditoria.
- Enrutado de consultas en una plataforma de expertos: el PASADHI Expert Router 0.1.0 (16.392 parametros) clasifica en 8 categorias con 82,5 % de exactitud y 1,3 ms de mediana, lo que permite despachar peticiones a modelos Ollama locales distintos en un entorno de oficina.
- Despliegue en malla de equipos de oficina: el consumo de memoria del perfil Hybrid L4 (178,7 MiB) y la comunicacion mTLS con transporte post-cuantico encajan en PC heterogeneos sin GPU dedicada, con la salvedad de que los pesos generativos aun no existen.
- Evaluacion comparativa de cuantizacion ternaria: el repositorio publica mediciones frente a un baseline Float32 de 112 KB (12,47 KB frente a 112 KB, 76,79 % frente a 83,93 % en 14 idiomas), util para equipos que estudian compromisos tamano-precisicion en modelos muy pequenos.
- Base para experimentos de seguridad post-cuantica: la combinacion X25519MLKEM768, mTLS y allowlists por rol sirve de referencia para prototipos de comunicacion resistente a computo cuantico entre nodos locales.
- Referencia metodologica para evaluacion honesta: la model card documenta explicitamente resultados negativos (0/300 en LWE ruidoso 4x4, 0/4 en CJK y 1/4 en hangul con hashing agnostico de alfabeto), lo que resulta util como plantilla de reporte de benchmarks sin sesgo de seleccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (medidos el 2026-12-13 sobre Windows 11 + Docker Engine 29.8.2, 8 CPUs logicos, VM de ~7,71 GiB):

| Escenario | Metrica | Valor |
|---|---|---|
| Kernel base-60 (`1+1=2` sobre 216.000 slots) | Latencia | 0,486 ms/cubo (2,25 ns/slot), 100 % exacto |
| RSA-2048 constant-time ladder select | Latencia | 0,0427 ms (baseline con ramas: 0,0397 ms) |
| Cubo de 10.500 claves RSA-2048 | Throughput | 0,1682 ms (62,44M claves/s) |
| ML-KEM `mod 3329` acotado (2x2) | Latencia | 1,571 ms |
| LWE ruidoso 4x4 (`e` en [-5,5]) | Acierto | 0/300 (0 %) |

Evaluacion multilingue sobre 56 ejemplos held-out disjuntos (entrenamiento con 42 frases semilla en 14 idiomas):

| Modelo | 14 idiomas (%) | Siguiente contexto (%) | Parafraseado (%) | Latencia media |
|---|---:|---:|---:|---:|
| PASADHI 512-Trit Unweighted | 50,00 | 44,64 | 47,06 | 1,192 ms |
| PASADHI MatrixFlds3D 60x60 Ternary QAT (12,47 KB) | 76,79 | 62,50 | 52,94 | 1,443 ms |
| Float32 2048-dim Logistic Baseline (112 KB) | 83,93 | 60,71 | 64,71 | 0,620 ms |
| gemma3:270m (subconjunto de 14 prompts) | 7,14 | 0,00 | 0,00 | 997,1 ms |
| gemma3:4b (subconjunto de 14 prompts) | 64,29 | 71,43 | 71,43 | 9.107,2 ms |
| Pathumma-llm-text-1.0.0:Q4_K_M (14 prompts) | 64,29 | 21,43 | 21,43 | 13.672,5 ms |

Prueba de carga en Docker: 100 peticiones concurrentes x 3 oleadas (N=300, 10 workers aislados), 0 errores, desviacion de salida `SD = 0,0` y `MAD = 0,0`; latencia de ida y vuelta media 8.867,86 ms, `SD = 1.225,73 ms`, `MAD vs media = 958,17 ms`, p95 = 10.802,76 ms.

Enrutador PASADHI Expert Router 0.1.0: 122 ejemplos de entrenamiento y 40 de held-out, 8 etiquetas, 16.392 parametros (149.113 bytes), 82,5 % de exactitud en held-out, 1,319 ms de mediana en caliente y 2,230 ms p95.

No hay resultados de MMLU, HumanEval, GSM8K ni RAG en la informacion disponible, porque no existen pesos generativos entrenados.

## Requisitos de hardware

- Pesos generativos: no aplica, al no haberse publicado checkpoints (`weights: null`).
- Huella de memoria teorica del perfil Hybrid L4: 178,7 MiB (BF16 en embeddings, INT8 en atencion, ternario 2 bits en MLP); la variante baseline densa se estima en 0,931 GiB en FP32 y 0,233 GiB en INT8.
- Componente realmente ejecutable (enrutador de 16.392 parametros mas kernels): cabe en CPU sin GPU dedicada; los benchmarks se realizaron con 8 CPUs logicos y ~7,71 GiB de RAM en VM.
- Aislamiento de aceleracion: los resultados de kernel usan `-O3 -mavx2 -mpopcnt`, por lo que se requiere una CPU con AVX2 y POPCNT para reproducir las cifras.
- Opciones de despliegue: el repositorio se ejecuta desde fuente (`python -m pasadhi_model.train_router`, `python -m pasadhi_model.router "..."`) y `pytest -q pasadhi_model/test_matrix_flds_3d.py`; para chat local se delega en Ollama (`ollama run pasadhi/pasadhi-v1`, perfil preview) con transporte PQC.
- No se documenta soporte para vLLM, llama.cpp ni TGI, al no haber pesos en formato GGUF o safetensors.
- Latencia y throughput: enrutador a 1,319 ms de mediana; kernels RSA a 0,0427 ms por seleccion y 62,44M claves/s por cubo; prueba de carga distribuida con p95 de 10,8 s en 10 workers concurrentes sobre Docker.

## Comparativa con modelos similares

| Aspecto | PASADHI-v1-0.25B-MatrixFlds3D | gemma3:270m (Ollama) | gemma3:4b (Ollama) | Pathumma-llm-text-1.0.0 Q4_K_M |
|---|---|---|---|---|
| Parametros | 251,13M (objetivo, sin pesos) | no disponible | no disponible | no disponible |
| Arquitectura | Hybrid GQA + Matrix Field 60x60x60 | transformer denso | transformer denso | transformer denso |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | MIT | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Pesos generativos publicados | No (`weights: null`) | Si | Si | Si |
| Exactitud 14 idiomas (14 prompts) | 76,79 % (con 56 prompts) | 7,14 % | 64,29 % | 64,29 % |
| Siguiente contexto (14 prompts) | 62,50 % (con 56 prompts) | 0,00 % | 71,43 % | 21,43 % |
| Latencia media (14 prompts) | 1,443 ms | 997,1 ms | 9.107,2 ms | 13.672,5 ms |

La comparacion directa no es equivalente: PASADHI se evaluo sobre 56 ejemplos held-out con frases semilla en 14 idiomas, mientras que los tres modelos Ollama se evaluaron sobre un subconjunto de 14 prompts. Las cifras de parafraseado colocan a PASADHI por debajo de los modelos densos (52,94 % frente a 64,71 % y 71,43 %), y las cifras de idiomas se ven afectadas por el sesgo de alfabeto documentado en CJK y hangul.

## Limitaciones y advertencias

- No hay pesos generativos pretrained: no es un chatbot utilizable directamente hasta que se complete el pretraining de fase 2 (objetivo ~5.000 millones de tokens) y se publiquen checksums.
- El perfil de memoria "Hybrid L4" y los parametros totales son estimaciones de diseno, no mediciones sobre un checkpoint real.
- Brecha de cuantizacion documentada en CJK y hangul: el QAT ternario cae a 0/4 en chino y japones y 1/4 en coreano con hashing estrictamente agnostico de alfabeto; se recomienda fallback Float32 o unigram cuando la exactitud en estas escrituras sea critica.
- Limite declarado en LWE ruidoso 4x4: 0/300 aciertos, por lo que no es apto para esa variante sin cambios de diseno.
- Separacion de privilegios: las predicciones del enrutador o del modelo no deben usarse como autoridad unica para tomar decisiones de seguridad; la model card lo advierte de forma explicita.
- Licencia MIT: el uso comercial esta permitido en los terminos del MIT, pero el proyecto advierte que no debe tratarse como producto estable en produccion.
- Repositorio vacio en Hugging Face (0,0 GB, 0 descargas, 1 like, creado y actualizado el 2026-12-25), por lo que no hay artefactos verificables en la ficha de Hugging Face.
- El aviso de model card se trunca en la seccion de seguridad; no se dispone del texto completo sobre politicas de uso.
- La cobertura multilingue se declara por tag y por un experimento de enrutado con 42 frases semilla, no por un modelo generativo medido en 14 idiomas.
- No hay informacion sobre sesgos sociales, toxicidad, contexto maximo ni comportamiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/campong/PASADHI-v1-0.25B-MatrixFlds3D
- Repositorio oficial: https://github.com/camponggogo/pasadhi
- Pagina del proyecto: https://campong.co.th/projects/pasadhi/
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25219440
- Registro de Ollama (perfil preview): https://ollama.com/pasadhi/pasadhi-v1
- White paper: https://github.com/camponggogo/pasadhi/blob/main/paper/PASADHI-v1-0.25B-MatrixFlds3D-White-Paper.pdf
