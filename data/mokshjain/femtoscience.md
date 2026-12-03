# mokshjain/FemtoScience

## Resumen

FemtoScience es un modelo de lenguaje cientifico de pequeno tamano entrenado desde cero por el autor independiente mokshjain (repositorio GitHub MJ10/FemtoScience), siguiendo la estela de Galactica. Se trata de un transformer de mezcla de expertos (MoE) con 994,04 millones de parametros totales y 229,10 millones activos por token, disenado especificamente para texto cientifico en ingles: articulos de investigacion, matematicas, codigo cientifico, quimica, proteinas y ADN.

La revision `main` es el modelo base final, resultado de un preentrenamiento en tres etapas (contexto 4K y luego 16K) sobre 250.000 millones de tokens vistos, provenientes de 116.380 millones de tokens unicos de fuentes publicas distribuidas en ocho dominios. Incorpora un tokenizador de 65.536 tokens consciente de la modalidad, con tokens atomicos para secuencias de aminoacidos, bases de ADN, SMILES, SELFIES y referencias bibliograficas.

Su relevancia actual reside en dos factores: por un lado, demuestra que un modelo de menos de 1.000 millones de parametros puede cubrir dominios cientificos especializados con un coste de inferencia muy bajo gracias al enrutado MoE; por otro, es completamente abierto (licencia MIT, pesos safetensors, receta de datos y scripts de entrenamiento publicados). Es un modelo base, no ajustado por instrucciones ni por seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), GQA, QK-Norm, RoPE theta=1e6 |
| Parametros totales | 994,04 M (980,41 M sin la cabeza MTP) |
| Parametros activos | 229,10 M por token |
| Longitud de contexto | 16.384 tokens (revision `main`); 4.096 en etapas 1 y 2a |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16; sesgos de enrutado `e_bias` en fp32) + codigo remoto de transformers |

## Arquitectura y entrenamiento

El modelo tiene 16 capas con `d_model=1024`. La capa 0 es densa con SwiGLU (`d_ff=2560`); las capas 1 a 15 son MoE con 1 experto compartido (`d_ff=512`) y 64 expertos enrutados (`d_ff=256`), seleccionando top-6 mediante enrutado sigmoide con balanceo por sesgo libre de perdida auxiliar. La atencion usa GQA con 16 cabezas de consulta y 4 de clave/valor (`head_dim=64`), QK-Norm, puerta sigmoide elemental en la salida de atencion y RoPE con theta de 1e6. El vocabulario es de 65.536 tokens con embeddings no compartidos. Durante el preentrenamiento se anadio una cabeza auxiliar MTP-1 (prediccion multi-token de profundidad 1, peso 0,3), publicada aparte en `mtp.safetensors` y utilizable para decodificacion especulativa sin perdida mediante el paquete nativo `femtoscience`.

El entrenamiento cubre 250.000 millones de tokens vistos sobre 116.380 millones unicos (unas 2,15 epocas de media) en tres etapas con contexto creciente de 4K a 16K. La composicion por dominios incluye papers (28,91B unicos), texto STEM educativo y enciclopedias (25,11B), matematicas (18,39B), codigo cientifico (14,74B), quimica (8,17B), proteinas de UniRef50 y SwissProt (7,96B), ADN de OpenGenome2 (5,00B) y trazas agenticas/de razonamiento (8,11B). No se documenta RLHF ni DPO: es exclusivamente un modelo base. La validacion reportada es BPB (bits por byte) sobre ocho dominios: 0,6494 en la revision final frente a 0,7354 en la etapa 1.

## Capacidades

- Generacion de texto cientifico en ingles: continuacion de articulos, resumenes y explicaciones tecnicas.
- Razonamiento matematico basico, con datos de FineMath y TinyGSM en el preentrenamiento.
- Generacion de codigo cientifico en Python, shell y notebooks, incluyendo codigo de quimica.
- Quimica: manejo de SMILES y SELFIES como tokens atomicos dentro de las etiquetas de modalidad correspondientes.
- Biologia molecular: secuencias de proteinas (un token por residuo) y de ADN (un token por base) mediante tokens atomicos.
- Citas bibliograficas: tramos de referencia delimitados por etiquetas de modalidad.
- Marcadores de chat y agentes reservados en el tokenizador (`im_start`, `think`, `tool_call`, `code_exec`), vistos solo en trazas de preentrenamiento; no implican un ajuste conversacional real.
- Decodificacion especulativa MTP-1 opcional a traves del paquete nativo `femtoscience`.
- Multilingue: no disponible; el modelo declara solo ingles.

## Casos de uso

- Extraccion y estructuración de literatura cientifica: dado que fue preentrenado con arXiv, PubMed y bio/med/chemRxiv, puede continuar o completar fragmentos de abstracts y secciones metodologicas en ingles con vocabulario tecnico consistente.
- Generacion asistida de codigo de quimica computacional: el tokenizador atomiza SMILES y SELFIES, lo que reduce la fragmentacion de moleculas y facilita tareas de conversion entre representaciones o generacion de scripts de RDKit.
- Anotacion de secuencias biologicas: con un token por residuo y por base, es adecuado para tareas de continuacion o clasificacion ligera de proteinas y ADN en pipelines de bioinformatica de bajo coste.
- Prototipado de asistentes cientificos: al ser un modelo base pequeno (229M activos), sirve como punto de partida para ajuste supervisado en dominios concretos antes de desplegar un asistente especializado.
- Investigacion sobre arquitecturas MoE eficientes: la receta completa (datos, etapas, hiperparametros en `training_metadata.json`) permite reproducir y estudiar el enrutado top-6 con balanceo por sesgo.
- Generacion de problemas y soluciones matematicas de nivel escolar y universitario basico, apoyandose en los datos de FineMath y TinyGSM.
- Experimentacion con decodificacion especulativa: la cabeza MTP-1 publicada permite medir aceleraciones de inferencia sin perdida en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta validacion en bits por byte (BPB) sobre ocho dominios:

| Revision | Etapa | Tokens vistos | Contexto | BPB validacion (8 dominios) |
|---|---|---:|---:|---:|
| `main` | Etapa 3 cooldown (base final) | 250B | 16.384 | 0,6494 |
| `stage2b-230B` | Etapa 2b midtrain | 230B | 16.384 | 0,7166 |
| `stage2a-215B` | Etapa 2a midtrain | 215B | 4.096 | 0,7321 |
| `stage1-185B` | Etapa 1 pretrain | 185B | 4.096 | 0,7354 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos del tronco (980M parametros), mas overhead de cache KV y activaciones; en la practica cabe en cualquier GPU consumer con 6-8 GB o mas.
- Cuantizacion: no se publican variantes cuantizadas; al no haber GGUF oficial, el despliegue en llama.cpp u Ollama requeriria conversion propia.
- GPU recomendadas: cualquier GPU moderna con soporte bf16 (RTX 3060 en adelante, A10, L4, A100, H100). Para lotes grandes, A100/H100 permiten mayor throughput.
- Despliegue: transformers (probado con 4.57 y 5.24) con `trust_remote_code=True`; vLLM, TGI o llama.cpp no estan documentados como soportados oficialmente para esta arquitectura MoE personalizada.
- Latencia y throughput: no disponibles. Con 229M parametros activos se espera una latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| FemtoScience | 994 M | 229 M | 16.384 | MIT | Base cientifico MoE, tokenizador de modalidad |
| Galactica (125M-1.3B) | 125M-1.3B | denso | 2.048 | CC BY-NC 4.0 | Referencia declarada; no comercial |
| SmolLM2-1.7B | 1,7B | denso | 8.192 | Apache 2.0 | Generalista, no cientifico |
| Qwen2.5-1.5B | 1,5B | denso | 32.768 | Apache 2.0 | Generalista multilingue |

La comparacion de rendimiento con estos modelos no esta disponible por ausencia de benchmarks publicados de FemtoScience.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado por instrucciones, ni para chat, ni para seguridad; no debe usarse directamente como asistente conversacional.
- Solo ingles; no hay soporte documentado de otros idiomas.
- Riesgo elevado de alucinacion en afirmaciones cientificas: al ser un modelo pequeno y no alineado, puede generar referencias, datos o resultados plausibles pero falsos.
- Los marcadores de chat y tool calling existen en el tokenizador pero no fueron entrenados con objetivos conversacionales, por lo que su uso en produccion no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; los datos provienen de fuentes web y cientificas con los sesgos habituales de estos corpus.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el codigo remoto requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- No hay variantes cuantizadas oficiales ni integracion verificada con motores de inferencia de alto rendimiento.
- Fecha de creacion del repositorio en 2026 y muy pocas descargas (42) y likes (0): ecosistema practicamente sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/mokshjain/FemtoScience
- Repositorio GitHub (codigo, receta de datos y scripts): https://github.com/MJ10/FemtoScience
- Paper: no disponible
- Blog o demo: no disponible
