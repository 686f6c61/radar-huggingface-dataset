# Iven55/Iven-Qwen3.5-9B-Director-GGUF

## Resumen

Iven-Qwen3.5-9B-Director-GGUF es una cuantizacion en formato GGUF (Q6_K, 6,5655 BPW) del modelo Iven-Qwen3.5-9B-Director v4-1M, un ajuste fino vertical de huihui-ai/Huihui-Qwen3.5-9B-abliterated orientado a la direccion de cine y a la generacion de prompts nativos para modelos de video generativo. El autor, Iven55, lo ha publicado en Hugging Face con licencia Apache 2.0 y 2.072 descargas acumuladas desde el 22 de diciembre de 2026.

El modelo resuelve un problema muy concreto: producir desgloses de storyboard (split de clips, continuidad entre planos y entre episodios, `continuity_bible`) y prompts en la sintaxis oficial de diez plataformas de video (Seedance 2.5, Kling 3.0, Veo 3.1, Sora 2, Runway Gen-4.5, Wan 2.5/2.6, Vidu Q2, Hailuo 2.3, Higgsfield Cinema Studio y XiaoYunque), todo en chino y en ingles. Su relevancia actual radica en la ventana de contexto de 1.048.576 tokens mediante extension YaRN (factor 4,0 sobre 262.144 originales), que permite mantener coherencia sobre guiones largos y series completas.

La arquitectura subyacente es Qwen3.5-9B, un transformer hibrido con 24 capas de atencion lineal Gated DeltaNet (coste de memoria O(1)) y solo 8 capas de atencion completa, con 8.953.803.264 parametros en total. El repositorio incluye tambien el proyector visual `mmproj-model-bf16.gguf` (0,858 GiB), lo que habilita entrada image-text-to-text sin haber entrenado la torre de vision (permanecio congelada durante el SFT y el DPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa (`head_count_kv=4`, `key_length=256`) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (YaRN ×4,0 sobre 262.144 nativos) |
| Tipos de cuantizacion | GGUF Q6_K (unico publicado en el repo; 6,5655 BPW) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Iven-Qwen3.5-9B-Director-Q6_K.gguf`, 6,854 GiB; mas `mmproj-model-bf16.gguf`, 0,858 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una variante "abliterated" (sin rechazo) de Qwen3.5-9B. Sobre esa base se aplico un LoRA completo en BF16 de 16 bits —no QLoRA de 4 bits— con SFT seguido de DPO "estable", ejecutado en una NVIDIA RTX PRO 6000 Blackwell de 96 GB. Los datos de entrenamiento son internos y no se detallan volumen ni composicion en la model card. Los hiperparametros reportados son: `eval_loss` minimo de 1,550 en la epoca 2 del SFT y, en DPO, `margin` de +8,15 con `entropy` de 1,366, valores que el autor presenta como los mas estables y diversos de su serie.

Los GGUF llevan incrustados los parametros YaRN: `qwen35.context_length = 1048576`, `qwen35.rope.scaling.type = "yarn"`, `qwen35.rope.scaling.factor = 4.0` y `original_context_length = 262144`. El autor reporta una evolucion v1 (aprendizaje 4-bit) → v2 (QLoRA a 4 bits en RTX 5090D) → v3 (BF16 completo en RTX 4090 48 GB) → v4-1M, donde la precision de entrenamiento pasa de 4 bits a BF16 completo y la ventana maxima sube de 256K a 1M.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con `pipeline_tag` image-text-to-text y modo de razonamiento controlable (el autor lo llama «思考 ON/OFF», es decir, con etiquetas think activadas o desactivadas).
- Desglose de guiones en clips y sub-planos (split de storyboard): `entry_state` / `exit_state`, cadena de estado de props (`prop_state_chain`), 15 combinaciones de encuadre y 6 tipos de transicion sin corte visible.
- Generacion de prompts en la sintaxis nativa de diez modelos de video: Seedance 2.0/2.5 y 2.5 Pro/S9, Kling 3.0/3.0 Omni, Google Veo 3.1, OpenAI Sora 2, Runway Gen-4.5, Wan 2.5/2.6, Vidu Q2, Hailuo 2.3, Higgsfield Cinema Studio y XiaoYunque.
- Gestion de referencias multi-imagen con nombres explicitos (`@图片1..@图片N` hasta 9 ranuras, `@音频N`, `@a`/`@b`) y bloqueo de riesgo local.
- `continuity_bible` y validacion de duracion (`duration_assessment`) para mantener coherencia entre planos y entre episodios (`ep-1 → ep`).
- Cobertura de 16 generos: crimen y accion ya no es el unico dominio; tambien drama vertical 9:16, wuxia, xianxia, ciencia ficcion, terror folclorico, cine historico, anime Sakuga, animacion de tinta 3D, TVC de producto, documental gastronomico, entre otros.
- Percepcion de imagen gracias al `mmproj` BF16 heredado del modelo base (la torre de vision se congelo durante el ajuste).
- Modo "S9 sin paja": salidas compactas con menos relleno.

## Casos de uso

- Produccion de storyboards para series verticales de 9:16: el modelo recibe la sinopsis y devuelve planos numerados en segundos enteros con ganchos en los primeros 3 segundos, aprovechando los 1.048.576 tokens de ventana para no perder el hilo entre episodios.
- Traduccion de guion a prompt para Veo 3.1: emite la estructura modular `[Visual Baseline] + [Shot N] + [Audio]` con lineas `SFX:`, `Dialogue:` y `Ambient noise`, lista para pegar en la plataforma sin post-procesado.
- Prompts de lote para Kling 3.0 en formato `[0-3s] / [3-6s] / [6-10s]` con la camara declarada antes de cualquier accion y una sola accion por plano.
- Produccion de spots (TVC) de producto: mantiene la incubacion de marca en continuidad entre tomas cortas y genera el bloque de efecto de sonido para sincronizacion de producto.
- Gestion de reparto y props en rodajes generativos: el `continuity_bible` y la cadena de estado anotan el estado de cada accesorio (por ejemplo, la posicion de una arma) entre planos y evitan los saltos de continuidad tipicos.
- Direccion de documentales gastronomicos y de artesania no material: genera prompts con la terminologia correcta de luz y lente, y hoja de secuencia de pasos de proceso.
- Prompts de referencia con imagen: con el `mmproj` importado y las ranuras `@图片1` a `@图片9` (hasta 9) genera prompts coherentes con imagenes aportadas de cada personaje o producto.
- Control de calidad y auditoria de guiones: se usa como evaluador que señala perdidas de coherencia, exceso de duraccion o transiciones mal declaradas antes de mandar las tomas a produccion.

## Benchmarks y rendimiento

| Metrica | v1 Gemma-4-12B | v2 QLoRA 4-bit | v3 BF16 completo | v4-1M (publicado) |
|---|---|---|---|---|
| `eval_loss` SFT (la mejor epoca) | — | 1,698 (ep2) | 1,583 (ep3) | 1,550 (ep2) |
| DPO `margin` / `entropy` | — | +14,15 / 1,322 | +9,24 / 1,324 | +8,15 / 1,366 |
| Ventana maxima | 128K | 256K | 256K | 1M (YaRN ×4,0) |
| Velocidad en Intel Arc B580 (16K) | ~38 tok/s | 40,9 tok/s | 45,6–46,0 tok/s | 42,5–45,7 tok/s |
| Blind test de 6 preguntas (think ON) | 0/6 (0,2417) | 4/6 (0,8467) | 5/6 (0,8750) | 5/6 (0,8750) |
| Blind test de 6 preguntas (think OFF) | — | 5/6 (0,8500) | 5/6 (0,8750) | 5/6 (0,8500) |

Nota aclaratoria: estas cifras son autocritos del autor en la model card, con evaluacion propia de 6 preguntas y sin un protocolo de benchmark publico comparable a MMLU, HumanEval o GSM8K. No hay publicados resultados de benchmarks estandar en la informacion disponible; en particular, el `t5_python_code` del blind test del autor produce 0,25/0,10 en regex complejas.

## Requisitos de hardware

- Inferencia minimo con cuantizacion Q6_K (6,854 GiB de pesos): cabe en GPUs de 12 GB con margen; el autor lo ha probado en Intel Arc B580 12 GB, RTX 3060 12 GB y RTX 4060 Ti 16 GB, reportando entre 42,5 y 45,7 tok/s en 16K.
- Memoria de KV Cache (según el propio repuesto del autor, referida al Q6_K):
  - 16K: 0,50 GiB FP16; 0,27 GiB Q8_0; 0,14 GiB Q4_0.
  - 64K: 2,00 GiB FP16; 1,06 GiB Q8_0; 0,56 GiB Q4_0.
  - 128K: 4,00 GiB FP16; 2,13 GiB Q8_0; 1,13 GiB Q4_0.
  - 256K: 8,00 GiB FP16; 4,25 GiB Q8_0; 2,25 GiB Q4_0 (cabe completo en 12 GB con KV Q4_0).
  - 1M: 32 GiB FP16; 17 GiB Q8_0; 9,00 GiB Q4_0. En 12 GB hay que usar descarga hibrida GPU+RAM; para 1M completo, GPU de 24 GB o mas.
- Despliegue: llama.cpp (`llama-server` con `--mmproj` y `-ngl 99`, probado con `llama.cpp@2.89.0`) y LM Studio; el tag `endpoints_compatible` sugiere compatibilidad con exploits atendidos mediante la API de texto de imagen.
- Tambien hay via de ejecucion nativa en RTX 4090 48 GB (para v3) y RTX PRO 6000 96 GB (para el entrenamiento v4); en inference se indica que 24 GB+ o cloud sirve para ventanas de 1M.
- La opcion principal recomendada para local con 16K–256K es `llama-server -m … --mmproj … --ctx-size 32768 -ctk q8_0 -ctv q8_0 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Iven-Qwen3.5-9B-Director-GGUF (v4-1M) | ~8,95 B | 1.048.576 (YaRN) | Apache 2.0 | Director de cine, prompts de video | GGUF Q6_K en HF |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated (base) | ~8,95 B | 256K original (sin YaRN del ajuste) | Apache 2.0 | Chat sin rechazo, uso general | HF (pesos BF16) |
| Qwen/Qwen3.5-9B | ~8,95 B | 262.144 original | Apache 2.0 | Chat multimodal uso general | HF |
| v3 del mismo autor (Full BF16) | ~8,95 B | 256K | Apache 2.0 | Director, solo Seedance | Repo anterior del autor |

No se han publicado datos de otros modelos de la misma categoria (directores de prompts de video) en la informacion disponible.

## Limitaciones y advertencias

- Base sin censura ("abliterated"): hereda la falta de rechazo del modelo base, por lo que puede producir contenido inapropiado si no se filtra en produccion. El autor restringe el uso a "creacion cinematografica legal y flujos de trabajo personales locales".
- Alucinaciones en prompts: el modelo puede inventar nombres de camara o terminologia de plataforma, ademas de las reglas oficiales; conviene validar contra la documentacion de cada plataforma de video.
- Regresiones en regex de Python: el autor mismo reporta fallos en grupos de captura y en el equilibrio de parentesis en el `t5_python_code` (0,25 y 0,10 en escenarios considerados); no sirve como sustituto de un modelo de codigo en tareas de validacion.
- Ambiguidad con los OS (voz en off): en tarjetas S9 de narracion interna puede etiquetar por error "sincronizacion labial"; hay que anadir la instruccion explicita de que el OS va en cerrado y no se sincroniza.
- Ventana de 1M con coste real: el KV Cache en FP16 en 1M ocupa 32 GiB; con 12 GB hay que usar Q4_0 (9 GiB) o descarga hibrida, lo que degrada el rendimiento.
- Idiomas: solo chino e ingles. No hay datos de rendimiento en castellano.
- Sin benchmarks publicos estandar (MMLU, HumanEval, GSM8K): las cifras del repositorio son de un blind test propio de 6 preguntas.
- Consistencia por generacion: el autor senala que en esquemas largos v4-1M puede devolver 4 tiempos donde v3 devolvia 8 sub-planos.
- El repositorio pesa 23 GB pero solo se publica una cuantizacion Q6_K; no hay Q4_K_M, Q5 o Q8 alternativas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iven55/Iven-Qwen3.5-9B-Director-GGUF
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Autores y herramientas relacionadas: LM Studio y Bionic (mencionados en la model card, sin URL en la informacion disponible)
