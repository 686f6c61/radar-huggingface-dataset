# Coldstack/editorial-photo-natural-v2

## Resumen

ColdStack `editorial-photo-natural-v2` es un adaptador LoRA de tipo cartucho para el modelo de difusion texto-a-imagen `black-forest-labs/FLUX.2-klein-base-4B`, desarrollado por Coldstack. Su proposito es corregir la deriva cromatica tipica de los modelos generativos —saturacion excesiva y paletas artificiales— acercando el resultado a la fotografia documental de camara real, sin perder nitidez. Se entrena sobre 280 fotografias reales con licencia CC0-1.0 y descripciones en ingles llano, sin palabras de activacion (zero trigger words).

El adaptador es deliberadamente sutil: aplica un pulido de camara natural controlado en lugar de un filtro estilizado agresivo. La model card reporta que en 13 de 16 prompts de prueba la saturacion p95 es estrictamente inferior a la del modelo base, con 2 empates y 1 caso superior. El repositorio ocupa 0,2 GB e incluye pesos en formato safetensors para Diffusers y para Musubi/ComfyUI en bf16.

Es relevante para flujos de fotografia de marca y editorial porque combina una licencia permisiva (Apache-2.0, heredada del modelo base) con una receta de entrenamiento reproducible y de bajo coste: 6,9 minutos en una RTX 3090. No obstante, al ser un LoRA de 4B y sin datos de benchmarks publicos mas alla del scorecard del autor, su evaluacion debe hacerse sobre el propio caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (texto-a-imagen) |
| Parametros totales | no disponible (el adaptador pesa 46,23 MB en bf16 y 92,43 MB en Diffusers) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | bf16 (pesos del adaptador); la cuantizacion del modelo base no se detalla |
| Idiomas soportados | no disponible (prompts en ingles en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 para Musubi/ComfyUI y variante Diffusers) |

## Arquitectura y entrenamiento

Se trata de un LoRA nativo en bf16 sobre el modelo de difusion `FLUX.2-klein-base-4B`. La receta declarada es: dimension 16, alpha 16, learning rate 1e-4, 200 pasos de entrenamiento con 20 pasos de calentamiento, resolucion 768x768 y el scheduler `flux2_shift`. El adaptador contiene 240 tensores en la variante bf16 (46,23 MB) y 160 tensores en la variante Diffusers (92,43 MB). El entrenamiento completo se ejecuto en 6,9 minutos sobre una RTX 3090, lo que indica un coste computacional muy bajo y una receta reproducible.

Los datos de entrenamiento son 280 fotografias reales de camara con licencia CC0-1.0, emparejadas con descripciones de escena en ingles llano y sin palabras de activacion. No se menciona uso de RLHF, DPO ni destilacion adicional; el adaptador se aplica sobre un modelo base no destilado, lo que segun el autor explica que el ajuste sea de pulido controlado y no de estilizacion dramatica. La innovacion principal es la trazabilidad de procedencia (CC0 + Apache-2.0) y el hecho de que el adaptador no requiere trigger words.

## Capacidades

- Generacion de imagen texto-a-imagen fotorrealista con paleta y nitidez proximas a fotografia documental de camara.
- Reduccion de saturacion excesiva y de la dominante naranja-verde (orange-teal) tipica de la generacion IA.
- Mejora de texturas organicas de materiales (ceramica, tejidos) y de tonos de exterior y estudio.
- Preservacion de microtextura de piel, con valores de Laplacian de piel cercanos a la referencia real.
- Funciona con prompts en ingles llano sin palabras de activacion.
- Compatible con el ecosistema Diffusers y con Musubi/ComfyUI mediante el fichero bf16.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen.
- No se documentan capacidades multilingues, de vision de entrada ni de audio.

## Casos de uso

- Fotografia de marca para fundadores y retratos: el adaptador suaviza la saturacion y la microtextura de piel hacia valores de camara real, adecuado para retratos corporativos generados con briefs sencillos en ingles.
- Imagenes de clinicas y oficinas: los grids de prueba del autor cubren estos entornos, donde el LoRA reduce tonos artificiales en superficies e iluminacion de interior.
- Producto y espacios de trabajo: util para mockups de producto donde importa la textura de materiales (ceramica, madera) y una paleta sobria.
- Cafeterias, estudios y exterior: el adaptador mejora tonos de exterior y estudio, segun el scorecard, aunque persiste cierta fraccion orange-teal.
- Pipelines de generacion por lotes en ComfyUI: el fichero bf16 de 46,23 MB se carga como LoRA estandar y permite aplicar el ajuste a muchos prompts sin trigger words.
- Prototipado rapido de direccion de arte: al entrenarse en 6,9 minutos en una RTX 3090, el equipo puede reentrenar variantes del cartucho para nuevos briefs con coste minimo.
- Evaluacion comparativa de fotorrealismo: el `metrics.json` incluido permite reproducir el scorecard de 16 prompts contra 30 fotos CC0 de referencia.

## Benchmarks y rendimiento

El autor publica un scorecard de 16 prompts de brief llano comparado con 30 fotografias CC0 de referencia y con el modelo base. No hay benchmarks estandar (MMLU, HumanEval, etc.) porque no aplican a un modelo de imagen.

| Metrica | Referencia CC0 (30 fotos) | FLUX.2-klein-base-4B | editorial-photo-natural-v2 (1.0x) | editorial-photo-natural-v2 (0.7x) |
|---|---:|---:|---:|---:|
| Saturacion natural (media p95 Sat) | 0,5353 | 0,7632 | 0,7064 (13/16 estrictamente menor, 2 empates, 1 mayor) | 0,7265 |
| Nitidez global (mediana Laplacian) | 241,39 | 339,36 | 286,07 (11/16 mas cerca de CC0) | 299,94 |
| Microtextura de piel (mediana Laplacian de piel) | 430,01 | 364,62 | 357,30 | 369,01 |
| Fraccion orange-teal | 15,74 % | 25,58 % | 25,95 % (11/16 menor que el base) | 26,75 % |

## Requisitos de hardware

- El adaptador en si ocupa 46,23 MB (bf16) o 92,43 MB (Diffusers); el requisito real de VRAM lo marca el modelo base FLUX.2-klein-base-4B, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas: el autor entreno en una RTX 3090; para inferencia se puede usar la misma gama consumer, aunque no se aportan cifras de VRAM.
- Cabe en GPU consumer: si, segun el entrenamiento en RTX 3090, pero sin datos de VRAM de inferencia publicados.
- Opciones de despliegue: Diffusers (variante `-diffusers.safetensors`) y Musubi/ComfyUI (variante bf16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| editorial-photo-natural-v2 | LoRA sobre FLUX.2-klein-base-4B | no aplica | Scorecard propio: saturacion 0,7064 vs 0,7632 del base | Apache-2.0 | Hugging Face |
| FLUX.2-klein-base-4B (base) | 4B (según nombre) | no aplica | Saturacion 0,7632, nitidez 339,36 | Apache-2.0 (segun model card del adaptador) | Hugging Face |
| Otros LoRA de fotorrealismo editorial | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste es sutil por diseno; no debe esperarse un cambio de estilo dramatico.
- La fraccion orange-teal apenas mejora respecto al base (25,95 % frente a 25,58 %), e incluso empeora ligeramente en la variante 0,7x (26,75 %).
- El renderizado de texto pequeno en etiquetas de envases (por ejemplo, bolsas de cafe) sigue limitado por el modelo base de 4B.
- La evaluacion se basa en 16 prompts y 30 fotos de referencia del propio autor; no hay validacion independiente.
- No se documentan sesgos demograficos ni geograficos del dataset de entrenamiento (280 fotos CC0).
- Riesgo de alucinacion visual inherente a los modelos de difusion; el adaptador no lo corrige.
- Licencia Apache-2.0 declarada, pero conviene verificar los ficheros `LICENSE` y `NOTICE` incluidos y la licencia efectiva del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se especifican idiomas soportados; los prompts de la model card estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/editorial-photo-natural-v2
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
