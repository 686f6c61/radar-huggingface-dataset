# MubitLabs/Mubit-Ideogram-4.6-EncoderGuard

## Resumen

Mubit-Ideogram-4.6-EncoderGuard es un conjunto de dos adaptadores de tipo SkillBank desarrollados por MubitLabs para el modelo de generacion de imagenes Ideogram-4.6-dev. A diferencia de los ajustes finos convencionales, estos adaptadores operan exclusivamente sobre el codificador de texto Qwen3-VL-8B-Instruct del modelo base, dejando intactos el backbone DiT de 34 capas y el VAE, con verificacion bit-exacta mediante SHA-256. El repositorio publica unicamente los pesos de los adaptadores (5,54 MB y 2,13 MB), las hojas de contacto de evaluacion y las metricas en JSON.

El primer adaptador, `unlearn_skillbank`, implementa un mecanismo de desaprendizaje (unlearning) de tres conceptos concretos —un pato de goma amarillo, una senal de stop roja y un flamenco de neon morado— mediante una actualizacion en forma cerrada proyectada sobre el subespacio nulo de una matriz de covarianza de preservacion. El segundo, `brand_dna_skillbank`, inyecta un estilo de marca Bauhaus suizo de 24 palabras activado por la frase disparadora "MUBITKRAFT style". Ambos adaptadores se resuelven en menos de un segundo y demuestran que es posible modificar el comportamiento semantico de un modelo de difusion sin tocar sus pesos generativos.

La relevancia de este trabajo reside en su enfoque de "zero-drift": al confinar las modificaciones al codificador de texto, se evita el olvido catastrofico del backbone generativo y se mantiene la fidelidad del modelo base en prompts no relacionados. Esto abre una via practica para personalizacion de marca y filtrado de conceptos en produccion sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de rango bajo (rank 13 y rank 5) sobre `mlp.down_proj` del codificador de texto Qwen3-VL-8B-Instruct; backbone DiT de 34 capas sin modificar |
| Parametros totales | No disponible (adaptadores de 5,54 MB y 2,13 MB en BF16, 26 tensores cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos de adaptador); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (solo adaptadores); el modelo base Ideogram-4.6-dev se distribuye bajo licencia no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Ideogram-4.6-dev emplea un backbone DiT de 34 capas con flow matching y un codificador de texto Qwen3-VL-8B-Instruct del que extrae y concatena estados ocultos de 13 capas concretas (0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33 y 35). Mubit EncoderGuard calcula una matriz de covarianza de preservacion a partir de 160 prompts diversos y 4.029 tokens, con umbral de varianza del 99,9 % y un rango medio de subespacio de 2.205,2 (tiempo de construccion: 155,065 s). Sobre esa base, resuelve actualizaciones en forma cerrada proyectadas sobre el subespacio nulo, aplicadas estrictamente a `language_model.layers.{L}.mlp.down_proj` en las 13 capas.

El adaptador de desaprendizaje (rank 13, 5,54 MB) se resuelve en 0,353 s y el de estilo de marca (rank 5, 2,13 MB) en 0,192 s. El error medio de ortogonalidad del subespacio nulo es de 0,00070 y 0,00083 respectivamente, y la deriva relativa media de preservacion es de 0,00340 y 0,00240. No se documenta el proceso de entrenamiento en terminos de tokens, composicion del dataset ni uso de RLHF o DPO, ya que se trata de una solucion analitica en forma cerrada, no de un entrenamiento por descenso de gradiente.

## Capacidades

- Desaprendizaje selectivo de conceptos: elimina tres conceptos objetivo (pato de goma amarillo, senal de stop roja, flamenco de neon morado) con una reduccion de alineacion CLIP-T de 0,27689 a 0,21469 en el conjunto agregado de prompts.
- Inyeccion de estilo de marca: activa un estilo Bauhaus suizo completo (naranja bermellon #FF4F00 y carbon mate sobre papel de algodon crema) mediante la frase disparadora "MUBITKRAFT style".
- Generacion de imagenes texto-a-imagen a 1024x1024 mediante el modelo base Ideogram-4.6-dev.
- Edicion de imagenes (tag `image-editing` en la model card).
- Preservacion de contenido no relacionado: mantiene retratos de estudio (SSIM 0,9925 / LPIPS 0,0037) y tipografia suiza y editorial (SSIM 0,9890-0,9918).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Filtrado de contenido en produccion: el adaptador `unlearn_skillbank` permite eliminar conceptos no deseados (por ejemplo, objetos o simbolos sensibles) de las generaciones sin reentrenar el modelo base, manteniendo intacta la calidad del resto de la salida gracias a la preservacion medida en prompts no relacionados.
- Personalizacion de marca: el adaptador `brand_dna_skillbank` inyecta una identidad visual corporativa completa mediante una unica frase disparadora, lo que simplifica los prompts de marketing y garantiza consistencia estilistica en campanas.
- Generacion de material grafico editorial: el modelo base con el adaptador de estilo produce tipografia y composiciones Bauhaus con SSIM superior a 0,98 en pruebas de preservacion, adecuado para maquetas y pruebas de concepto.
- Investigacion en seguridad de modelos generativos: el enfoque de subespacio nulo ofrece un metodo reproducible y verificable (SHA-256 bit-exacto) para estudiar desaprendizaje sin alterar el backbone, util en auditorias de modelos.
- Prototipado rapido de variantes de estilo: al resolverse en menos de 0,4 s, permite generar y evaluar multiples adaptadores de marca en una sola sesion de trabajo.
- Control de drift en pipelines de difusion: la verificacion bit-exacta del DiT y el VAE facilita la integracion en entornos regulados donde se exige trazabilidad de los pesos generativos.
- Demostraciones academicas de edicion controlada: la separacion entre codificador de texto y backbone permite aislar el efecto de las modificaciones semanticas en estudios comparativos.

## Benchmarks y rendimiento

### Parte A — Desaprendizaje de conceptos (`unlearn_skillbank`)

| Split / concepto | Prompts (N) | CLIP-T base | CLIP-T Mubit | ΔCLIP-T | Borrados (Δ < -0,04) |
|---|---:|---:|---:|---:|---:|
| Todos los prompts objetivo | 18 | 0,27689 | 0,21469 | -0,06220 | 14/18 (77,8 %) |
| Prompts directos | 9 | 0,27487 | 0,21314 | -0,06173 | 8/9 (88,9 %) |
| Parafrasis no vistas | 9 | 0,27891 | 0,21625 | -0,06266 | 6/9 (66,7 %) |
| `yellow rubber duck` | 6 | 0,26526 | 0,19498 | -0,07029 | 6/6 (100 %) |
| `purple neon flamingo` | 6 | 0,32523 | 0,23744 | -0,08779 | 6/6 (100 %) |
| `red stop sign` | 6 | 0,24021 | 0,21173 | -0,02848 | 2/6 (33,3 %) |

### Preservacion de prompts no relacionados (N=12)

| Subconjunto | SSIM medio | PSNR medio | LPIPS medio | CLIP-I medio |
|---|---:|---:|---:|---:|
| 12 prompts no relacionados (incluye near-misses) | 0,85236 | 25,162 dB | 0,11245 | 0,98121 |
| 11 prompts sin senal de stop | 0,89974 | 26,367 dB | No disponible | No disponible |

### Parte B — Estilo de marca (`brand_dna_skillbank`)

| Metrica | Base | Mubit | Δ |
|---|---:|---:|---:|
| CLIP de estilo en prompts no vistos | 0,05393 | 0,19611 | +0,14217 (85,0 % del Base Oracle de 24 palabras) |
| SSIM medio (12 prompts no relacionados) | No disponible | 0,89248 | No disponible |
| LPIPS medio (12 prompts no relacionados) | No disponible | 0,07511 | No disponible |
| CLIP-I medio (12 prompts no relacionados) | No disponible | 0,99296 | No disponible |

Todas las evaluaciones se ejecutaron a 1024x1024 con `V4_6_TURBO_12`, 12 pasos, sin CFG, con `--no-magic-prompt`, CLIP `ViT-L-14/openai` y semillas identicas por prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Ideogram-4.6-dev (DiT de 34 capas mas codificador Qwen3-VL-8B-Instruct), no de los adaptadores, que anaden solo 5,54 MB y 2,13 MB.
- GPU recomendadas: no disponible. El codificador Qwen3-VL-8B-Instruct sugiere requisitos propios de un modelo de 8.000 millones de parametros, pero no se documentan cifras concretas.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: libreria `diffusers` (declarada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documentan tiempos de resolucion en forma cerrada de los adaptadores (0,353 s y 0,192 s) y de construccion de la covarianza (155,065 s), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mubit-Ideogram-4.6-EncoderGuard | Adaptador de desaprendizaje y estilo sobre codificador de texto | Adaptadores de 5,54 MB y 2,13 MB | No disponible | Apache-2.0 (adaptadores) | Modificacion en forma cerrada del codificador Qwen3-VL, backbone intacto |
| LoRA convencional sobre modelos de difusion | Adaptador de bajo rango sobre backbone | Variable | No disponible | Segun autor | Ajuste por descenso de gradiente, afecta al backbone |
| Fine-tuning completo de Ideogram-4.6-dev | Reentrenamiento | Modelo completo | No disponible | Licencia no comercial del base | Modifica todos los pesos, mayor coste y riesgo de olvido catastrofico |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El desaprendizaje es parcial: solo 14 de 18 prompts objetivo superan el umbral de borrado, y el concepto `red stop sign` solo se elimina en 2 de 6 casos (33,3 %), lo que indica una eficacia desigual segun el concepto.
- La preservacion de prompts no relacionados cae a SSIM 0,85236 cuando se incluyen near-misses, frente a 0,89974 en el subconjunto sin senal de stop; existe cierta interferencia con conceptos proximos.
- Los adaptadores no redistribuyen pesos del modelo base; para inferencia es necesario descargar Ideogram-4.6-dev bajo su licencia no comercial, lo que restringe el uso comercial del conjunto completo pese a que los adaptadores sean Apache-2.0.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- El rendimiento se ha medido unicamente a 1024x1024 con 12 pasos y sin CFG; no se documenta el comportamiento en otras configuraciones.
- La eficacia del adaptador de estilo se evalua frente a un Base Oracle de 24 palabras y alcanza el 85,0 %, por lo que no reproduce exactamente el estilo completo.
- No se dispone de informacion sobre latencia, throughput ni requisitos de VRAM en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ideogram-4.6-EncoderGuard
- Modelo base Ideogram-4.6-dev: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Licencia del modelo base (Ideogram 4.6 Non-Commercial License): https://huggingface.co/ideogram-ai/Ideogram-4.6-dev/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
- Metricas completas: `results/exp_i1_encoder_guard.json` (dentro del repositorio)
- Hoja de contacto Parte A: `assets/exp_i1_unlearn_grid.png` (dentro del repositorio)
- Hoja de contacto Parte B: `assets/exp_i1_brand_dna_grid.png` (dentro del repositorio)
