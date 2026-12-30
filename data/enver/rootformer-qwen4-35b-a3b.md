# enver/rootformer-qwen4-35b-a3b

## Resumen

Rootformer v26 (`Rootformer-Qwen4-35B-A3B`) es un adaptador estrictamente causal y condicionado por sesion arabe, publicado por el autor `enver` sobre el modelo base `Qwen/Qwen4-35B-A3B`. No modifica los pesos del modelo base: los 35B parametros de Qwen4 permanecen congelados en BF16 sin perdida, y el adaptador anade 114.912.176 parametros (un 0,33 % del total) repartidos en las 40 capas de la red.

Su objetivo concreto es mejorar la traduccion de arabe clasico y academico hacia ingles, incorporando una arquitectura de tres pilares inspirada en la linguistica arabe clasica: raices trilíteras y cuadrilíteras al estilo de Khalil, sintaxis basri (`naẓm`, 392 `ʿawāmil`) y vectores continuos de `ḥarakāt`/`ḍabṭ` al estilo de Ibn Jinni. El adaptador pesa 229,85 MB en safetensors y se distribuye bajo licencia Apache 2.0.

La relevancia ahora radica en que demuestra una via de especializacion muy economica (0,33 % de parametros extra) con una propiedad fuerte: paridad exacta con el modelo base en prompts no arabes (`max_logit_diff = 0.000e+00`), de modo que su uso en produccion no degrada el comportamiento general de Qwen4 en ingles o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer hibrido MoE con 30 capas `GatedDeltaNet` (atencion lineal) y 10 capas `full_attention`, con 256+1 expertos MoE |
| Parametros totales | 35B en el modelo base congelado + 114.912.176 en el adaptador (0,33 % del total); el adaptador es de 229,85 MB |
| Parametros activos | No disponible de forma explicita en la model card (el nombre del modelo indica configuracion MoE `A3B`, es decir, aproximadamente 3B activos, pero no se detalla en el texto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `bfloat16`; el adaptador se publica en safetensors BF16) |
| Idiomas soportados | Arabe (`ar`), ingles (`en`) y codigo; especializado en arabe clasico y traduccion arabe-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rootformer_qwen4_35b_a3b_v26_adapter.safetensors`, 229,85 MB, SHA-256 `49b051a532c1fef8e69eae7437b2bcadf42c3dffa5a5e16010452993f16b1e5d`) |

## Arquitectura y entrenamiento

El adaptador se acopla a las 40 capas del modelo base sin tocar ningun peso del mismo (cero pesos LoRA sobre capas base). Su diseno tiene tres componentes: un codificador morfologico y sintactico compartido de 82.960 parametros que realiza busqueda de raices trilíteras y cuadrilíteras (`اتّصال → و-ص-ل`, `عَادَ → ع-و-د`, `السَّيَّارَة → س-ي-ر`), un vector continuo de 8 dimensiones de `ḥarakāt`/`ḍabṭ` y un seguimiento de los 392 `ʿawāmil` basries con clase de regente activa; el pilar B1, compuesto por 10 capas `full_attention` con 7.703.040 parametros que anaden proyecciones QKV de flujo de raices residual (`8Q / 1KV`) y de flujo sintactico basri (`8Q / 1KV`) con actualizaciones causales capa a capa; y el pilar B2, con 30 capas `GatedDeltaNet` y 6.176.160 parametros que inyectan puentes residuales condicionados por raiz sobre `linear_attn.out_proj`. El pilar C anade un banco SwiGLU de 4 expertos (`top_k = 2`, `d_inter = 128`) en las 32 capas MoE L8..39 con 100.950.016 parametros, enrutado a partir de `[r_stream; s_stream; h_in]` y ejecutado en paralelo al MoE congelado de Qwen4 mediante una ruta `einsum` por lotes sin sincronizacion GPU-CPU por capa.

El mecanismo clave de control es `ar_session_mask`: permanece a 0 en prompts puramente ingleses, de codigo Python, logica o SWE, produciendo una diferencia de logits exactamente nula respecto al modelo base; cuando aparece escritura arabe en la conversacion, pasa a 1 de forma estrictamente causal (sin mirar al futuro) y se mantiene activa durante la generacion posterior en ingles o arabe para que los tres pilares guien traduccion y citas. El adaptador se entreno sobre datasets curados etiquetados `v28` y `v28.1` (tag de ejecucion interno `v3.1`); la model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion de arabe clasico y academico a ingles, con mejora sustancial en corpus de libros disjuntos.
- Generacion de texto general en ingles y arabe, heredada del modelo base congelado Qwen4-35B-A3B.
- Generacion y comprension de codigo (el adaptador no altera el rendimiento en Python, ya que la mascara permanece a 0).
- Razonamiento y logica en prompts no arabes con paridad exacta respecto al modelo base.
- Manejo de citas coranicas en traduccion, con supresion de citas erroneas en los conjuntos evaluados (0 citas incorrectas en Suite 5).
- Analisis morfologico implicito de raices arabes y seguimiento de regentes sintacticos basries.
- Capacidad de mantener sesiones bilingues: una vez activada por texto arabe, la mascara guia la generacion en ingles posterior.
- Tool calling, function calling y uso de agentes: no disponible (no se menciona en la model card).
- Vision y audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Traduccion de textos academicos y obras clasicas arabes al ingles: el adaptador mejora el chrF++ de 47,920 a 63,788 en corpus de libros disjuntos (Suite 6), por lo que es adecuado para editoriales, digitalizacion de patrimonio y proyectos de traduccion asistida donde la terminologia clasica es abundante.
- Verificacion y correccion de citas coranicas en documentos: en la Suite 5, el modelo reduce de 4 a 0 las citas erroneas en 50 sondas; util en pipelines de publicacion religiosa o academica que requieren precision en referencias.
- Atencion al cliente en ingles con clientes araboparlantes: la mascara `ar_session_mask` permite que, tras un mensaje en arabe, la generacion posterior en ingles mantenga el estilo especializado sin degradar los turnos en ingles puro.
- Pipelines de generacion de codigo en produccion: al mantener paridad exacta con Qwen4 en prompts Python y SWE (`max_logit_diff = 0.000e+00`), el modelo puede sustituir al base sin recalibrar evaluaciones de codigo ni introducir regresiones.
- Investigacion linguistica computacional sobre sintaxis basri: los 392 `ʿawāmil` y los vectores de `ḥarakāt` permiten analizar como se representa el regimen sintactico en las capas internas del modelo, con potencial para estudios de interpretabilidad.
- Sistemas de gestion documental juridica o religiosa en paises arabes: el modelo traduce y preserva el vocabulario tecnico clasico sin los bucles de generacion observados en el base (0 bucles en Suite 4 y Suite 6).
- Generacion bilingue de contenidos educativos: se puede usar para producir glosarios arabe-ingles con terminologia clasica, aprovechando la capacidad de raiz y analisis morfologico implicita del adaptador.

## Benchmarks y rendimiento

Los resultados se obtuvieron en BF16 sin perdida sobre `RTX PRO 6000 Blackwell 96 GB` y comparan frente al modelo base `Qwen4-35B-A3B`.

| Benchmark | Stock Qwen4-35B-A3B (BF16) | Rootformer v26 (+229,85 MB) | Delta / IC 95 % bootstrap emparejado (B=4000) | Gate |
|---|---:|---:|---|---|
| Paridad no arabe (EN + Python, logits y 4/4 prompts) | Ref | `max_logit_diff = 0.000e+00` | Exacto 0,0 (4/4 identicos caracter a caracter) | PASS (`G_Q4_1`) |
| Base congelada y cero fugas | Ref | 100 % congelado, 0 LoRA, 0 fugas (185.942 6-gramas) | Verificado | PASS (`G_Q4_2`, `G_Q4_3`) |
| Suite 6: arabe clasico a ingles, libros disjuntos (REP36@900tok) | 47,920 (BLEU 25,23) | 63,788 (BLEU 44,01) | +15,868 chrF++ de corpus / +18,78 BLEU (por documento +16,71, IC 95 % [+13,03, +20,51], 0 bucles, 0 citas erroneas) | PASS (`G_Q4_7`) |
| Suite 4: guarda de arabe clasico a ingles (24ch@900tok) | 40,043 (0 bucles) | 48,039 (0 bucles) | +7,996 chrF++ de corpus (por documento +7,66, IC 95 % [+4,75, +11,62]) | PASS (`G_Q4_7`) |
| Suite 5: citas coranicas no vistas (50 sondas cada una) | 5A 47/50 (w=4) \| 5B 40/80 (w=0) | 5A 50/50 (w=0) \| 5B 52/80 (w=0) | 5A +3 (4 -> 0 citas erroneas); 5B +12 aciertos (50 % -> 65 %, 0 erroneas) | PASS (`G_Q4_6`) |
| FLORES-200 MSA arabe a ingles, guarda (60 frases) | 62,191 chrF++ | 62,034 chrF++ | -0,157 (dentro de la guarda de -0,50) | PASS (`G_Q4_8`) |
| Suite 1: filologia clasica sin pistas (56 sondas) | 36/56 (64,29 %) | 40/56 (71,43 %) | +4 (IC 95 % [-0,0179, +0,1786] incluye 0; objetivo 45/56 no alcanzado) | FAIL (`G_Q4_5`) |
| Arabe conversacional y MCQ (Stage 28 C + D) | C 12/14 \| D 9/12 | C 11/14 \| D 10/12 (0 secuestros, 0 CJK) | D +1 (resuelto D03 `اتّصال → وصل`), C -1 (fallo por 1 item del corte 12/14) | FAIL (`G_Q4_4`) |

De las 8 puertas preregistradas pasan 6 (`all_gates_pass: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador anade solo 229,85 MB en BF16, por lo que el requisito dominante es el del modelo base Qwen4-35B-A3B (35B parametros en BF16, aproximadamente 70 GB de pesos si no se cuantiza; no confirmado en la documentacion).
- GPU recomendadas: el adaptador se evaluo en `RTX PRO 6000 Blackwell 96 GB` en BF16 sin perdida. Para el modelo base completo en BF16 haria falta una GPU de 80-96 GB (A100 80 GB, H100 80 GB, RTX PRO 6000 96 GB), no confirmado para otras configuraciones.
- Cabe en GPU de consumo: no disponible. El modelo base de 35B no cabe en BF16 en una RTX 4090 de 24 GB; con cuantizacion agresiva no hay datos publicados en la model card. El adaptador, por si solo, es pequeno (229,85 MB) pero requiere el modelo base.
- Opciones de despliegue: el adaptador es compatible con la libreria `transformers` (tag `transformers`, arquitectura `rootformer_qwen4_adapter`), con `safetensors` y con `endpoints_compatible` segun las etiquetas del repositorio. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; y llama.cpp no soporta safetensors de PyTorch.
- Latencia y throughput: no disponibles. La model card menciona una ruta de inferencia `einsum` por lotes con 0 sincronizaciones GPU-CPU por capa, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada; la model card indica explicitamente que no existe todavia una ablacion aparejada de MoE no-root sobre Qwen4-35B. La tabla siguiente contrasta el modelo consigo mismo y con sus variantes de control descritas:

| Modelo | Parametros | Contexto | Rendimiento en arabe clasico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stock Qwen4-35B-A3B (BF16) | 35B | No disponible | Suite 6: 47,920 chrF++ (BLEU 25,23); Suite 4: 40,043; Suite 5: 47/50 y 40/80 | No disponible en esta ficha | Uso base |
| Rootformer v26 (+229,85 MB) | 35B + 114,9M (0,33 %) | No disponible | Suite 6: 63,788 chrF++ (BLEU 44,01); Suite 4: 48,039; Suite 5: 50/50 y 52/80 | Apache 2.0 | Hugging Face: `enver/rootformer-qwen4-35b-a3b` |
| MoE plano con puerta arabe (ablacion pendiente) | 114,9M objetivo | No disponible | No disponible | No disponible | No publicada |
| Otros modelos comparables de 30-40B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dos de las ocho puertas preregistradas no se superan: la Suite 1 de filologia clasica sin pistas queda en 40/56 (objetivo 45/56) con un IC 95 % que cruza el cero, y la tarea de chat arabe Stage 28 C queda en 11/14, por debajo del corte de 12/14.
- La mejora de +15,87 chrF++ (+18,78 BLEU) en la Suite 6 no es atribuible aisladamente a la atencion por raices, porque el autor no ha entrenado una ablacion aparejada de MoE arabigo sin raices khalilianas, sintaxis basri ni `ḥarakāt`. El delta refleja el efecto combinado de arquitectura y corpus curado.
- El modelo esta especializado en traduccion de arabe clasico y academico a ingles, no en conversacion arabe informal; en chat cotidiano puede rendir por debajo del base (un punto menos en Stage 28 C).
- Riesgo de alucinacion en citas coranicas: en la Suite 5B el modelo acierta 52 de 80 sondas (65 %) con 0 citas erroneas; el 35 % restante se queda sin cita correcta y debe verificarse en cualquier uso sensible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `Qwen/Qwen4-35B-A3B`, que no se detallan en la informacion proporcionada.
- El adaptador esta pensado para inferencia en BF16 sin perdida sobre el checkpoint `rev c93e56b88723` de Qwen4; fijar esa revision es importante para reproducir la paridad exacta de logits.
- La ruta de inferencia documentada es `transformers`; el soporte en otros motores (vLLM, TGI, llama.cpp) no esta documentado y requeriria validacion.
- La paridad exacta con el modelo base solo se ha verificado en ingles y Python; para otros idiomas distintos del arabe no hay garantias publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/enver/rootformer-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluacion v26 (turn87, Qwen4 Rootformer): `reports/v26_turn87_qwen4_rootformer_report.json` en el repositorio del modelo
- Showcase de 14 prompts: `reports/v26_turn87_qwen4_14_prompt_showcase.json` en el repositorio del modelo
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
