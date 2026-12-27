# BellXP/SubPolar-Pretrain-Checkpoints

## Resumen

SubPolar-Pretrain-Checkpoints es un repositorio de 37 checkpoints de preentrenamiento en BF16 publicados por BellXP sobre arquitecturas Qwen3 de tres tamanos (150M, 400M y 1.3B). El objetivo del proyecto no es distribuir un modelo final listo para produccion, sino documentar y liberar los resultados de una campana de investigacion sobre **SubPolar**, un metodo de optimizacion por subespacios y descomposicion polar disenado para reducir el estado del optimizador durante el preentrenamiento y el postentrenamiento de parametros completos de LLM.

Los checkpoints se entrenaron sobre FineWeb-Edu tokenizado con el tokenizador de Qwen3, con longitud de secuencia L=1024 y lote global de 512 (524.288 tokens por paso). El repositorio ocupa 37,1 GB e incluye, por cada subcarpeta, siete ficheros autocontenidos: config.json, generation_config.json, model.safetensors, tokenizer.json, tokenizer_config.json, vocab.json y merges.txt. La relevancia actual reside en que permite reproducir y comparar variantes de optimizacion (Muon, AdamW, GaLore2, APOLLO, SCALE, FIRA y distintas configuraciones de SubPolar) bajo un protocolo identico, algo poco habitual en repositorios publicos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (no se detalla en la informacion disponible si es densa o MoE; los tamanos 150M, 400M y 1.3B y las dimensiones d=768, d=1024 y d=2048 apuntan a modelos densos) |
| Parametros totales | Tres variantes: Qwen3-150M, Qwen3-400M y Qwen3-1.3B |
| Parametros activos | No disponible (no se indica que sean MoE) |
| Longitud de contexto | 1024 tokens durante el preentrenamiento (L=1024); no se especifica la ventana maxima de inferencia |
| Tipos de cuantizacion | Pesos publicados en BF16; no se listan variantes GGUF, INT8 ni FP8 para inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con tokenizer.json, vocab.json y merges.txt |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura Qwen3 en configuracion decoder-only. Segun la model card, Qwen3-150M usa d=768 con embeddings atados (tied embeddings) y se entrena durante 6.000 pasos (3,15B tokens); Qwen3-400M usa d=1024 con embeddings atados y 16.000 pasos (8,39B tokens); Qwen3-1.3B usa d=2048 con embeddings no atados y 40.000 pasos (20,97B tokens). El protocolo comun es FineWeb-Edu tokenizado con el tokenizador Qwen3, secuencia de 1024 tokens y lote global de 512, lo que equivale a 524.288 tokens por paso.

La innovacion tecnica central es **SubPolar**, que combina optimizacion en subespacios de rango reducido (r=d/2 o r=d/4) con descomposicion polar y realineamiento ortonormal. La model card reporta el estado del optimizador (hidden-2D y total state en MiB) para cada variante, mostrando reducciones sustanciales frente a AdamW en FP32. Por ejemplo, en Qwen3-150M, SubPolar con r=384 ocupa 114,10 MiB de estado total frente a 1.466,41 MiB de AdamW FP32, con una perdida de validacion de 3,0897 frente a 3,1078. Se comparan tambien Muon (BF16 y FP8), Muon-8bit, AdamW-8bit, GaLore2, APOLLO, APOLLO-Mini, SCALE y FIRA, ademas de ablaciones de SubPolar (sin realineamiento NS1, soft-polar con alpha=0,15, reseteo periodico cada 200 pasos, ortho-res 1.0 y 0.5, y SubPolar-Vocab). No se menciona RLHF ni DPO en esta fase de preentrenamiento; el repositorio enlaza checkpoints SFT (21) y RLVR (22) separados.

## Capacidades

- Generacion de texto autoregresiva en ingles, con pipeline text-generation y compatibilidad con endpoints.
- Preentrenamiento base: los checkpoints son modelos de preentrenamiento, no ajustados para instrucciones ni chat.
- Razonamiento y codigo: no se documentan capacidades especificas de razonamiento, matematicas o codigo en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidad especial: los checkpoints sirven como material de investigacion para comparar algoritmos de optimizacion con memoria reducida; no se declara modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de optimizacion: cargar cada subcarpeta (por ejemplo qwen3-1.3b/subpolar/r1024) y comparar curvas de perdida de validacion y ZS-6 frente a Muon, AdamW y GaLore2 bajo el mismo protocolo de FineWeb-Edu.
- Investigacion sobre eficiencia de memoria en entrenamiento: usar las metricas de estado del optimizador (hidden-2D y total state en MiB) para evaluar el ahorro de SubPolar frente a AdamW FP32 en modelos de 150M a 1.3B.
- Punto de partida para fine-tuning posterior: los checkpoints de preentrenamiento en BF16 pueden inicializar ajustes supervisados o RLVR, tal como sugiere el enlace a los repositorios SFT y RLVR del autor.
- Estudio de ablaciones: las variantes r384-lr6e-3-no-ns1, r384-lr6e-3-alpha0.15, r384-res1.0 y r384-spvocab permiten aislar el efecto de cada componente de SubPolar.
- Validacion de pipelines de carga: el repositorio incluye instrucciones para transformers y vLLM (descarga por subcarpeta con snapshot_download), util para probar despliegues multi-checkpoint sin config.json raiz.
- Docencia y formacion: modelos pequenos (150M y 400M) con pesos BF16 y tokenizador incluido son adecuados para demostrar tecnicas de optimizacion en subespacios en entornos academicos.

## Benchmarks y rendimiento

La model card proporciona perdida de validacion y una metrica ZS-6 (%) para cada checkpoint del conjunto semilla 1337. Los datos disponibles para Qwen3-150M y parte de Qwen3-400M son los siguientes:

| Checkpoint | Perdida val. | ZS-6 (%) | Estado total (MiB) |
|---|---:|---:|---:|
| qwen3-150m/muon/bf16 | 3,0458 | 48,02 | 1.034,41 |
| qwen3-150m/muon/8bit | 3,0495 | 48,00 | 962,72 |
| qwen3-150m/subpolar/r384-lr6e-3 | 3,0897 | 46,99 | 114,10 |
| qwen3-150m/adamw/8bit | 3,0919 | 47,66 | 372,33 |
| qwen3-150m/adamw/fp32 | 3,1078 | 46,93 | 1.466,41 |
| qwen3-150m/subpolar/r192 | 3,2036 | 45,89 | 60,43 |
| qwen3-150m/galore2/r192 | 3,2865 | 46,06 | 1.090,66 |
| qwen3-150m/apollo/r192-lr3e-3 | 3,3020 | 45,57 | 1.090,66 |
| qwen3-150m/scale | 3,3430 | 44,38 | 890,41 |
| qwen3-150m/apollo/mini | 3,4250 | 43,80 | 891,45 |
| qwen3-400m/muon/bf16 | 2,7316 | 53,29 | 1.703,41 |
| qwen3-400m/muon/8bit | 2,7340 | 53,34 | 1.446,25 |
| qwen3-400m/adamw/8bit | 2,7617 | 52,66 | 825,55 |
| qwen3-400m/adamw/fp32 | 2,7629 | 52,63 | 3.251,41 |

La informacion proporcionada se corta en la tabla de Qwen3-400M y no incluye los resultados de Qwen3-1.3B ni la Tabla B con medias de 3 semillas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,3 GB para Qwen3-150M (395,9 MB por subcarpeta), 0,86 GB para Qwen3-400M (863,9 MB) y 3,42 GB para Qwen3-1.3B (3,42 GB por subcarpeta), sin contar activaciones ni cache KV.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede cargar el modelo de 1.3B en BF16; para los de 150M y 400M basta una GPU consumer de gama media.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares; no se especifican requisitos de A100 u H100.
- Opciones de despliegue: transformers (AutoModelForCausalLM con device_map="auto") y vLLM mediante descarga por subcarpeta con snapshot_download; no se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de memoria para entrenamiento: el estado del optimizador varia entre 60,43 MiB (SubPolar r=192 en 150M) y 3.251,41 MiB (AdamW FP32 en 400M), dato relevante para planificar presupuesto de VRAM en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubPolar-Pretrain-Checkpoints (Qwen3-150M/400M/1.3B) | 150M, 400M, 1.3B | 1024 en preentrenamiento | Checkpoints de investigacion con optimizadores de subespacio | Apache 2.0 | Hugging Face, 37 checkpoints |
| Muon (BF16/FP8) sobre Qwen3 | Mismos tamanos | 1024 | Optimizador de matriz completa | Apache 2.0 (dentro del mismo repo) | Incluido en el repositorio |
| AdamW (FP32/8bit) sobre Qwen3 | Mismos tamanos | 1024 | Optimizador estandar de referencia | Apache 2.0 (dentro del mismo repo) | Incluido en el repositorio |
| GaLore2 / APOLLO / SCALE / FIRA sobre Qwen3 | Mismos tamanos | 1024 | Optimizacion de bajo rango alternativa | Apache 2.0 (dentro del mismo repo) | Incluido en el repositorio |

La comparativa mas directa es interna al propio repositorio, ya que todos los metodos comparten arquitectura, datos y protocolo. No se dispone de comparaciones con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Son checkpoints de preentrenamiento, no modelos instructivos: no estan ajustados para seguir instrucciones ni para conversacion.
- Entrenados exclusivamente en ingles (FineWeb-Edu); el rendimiento en otros idiomas no esta documentado.
- Ventana de contexto de entrenamiento limitada a 1024 tokens; no se especifica soporte para contextos mayores en inferencia.
- La tabla de resultados disponible corresponde a una unica semilla (1337); la model card advierte que las comparaciones estadisticas en Qwen3-150M deben usar la Tabla B con medias de 3 semillas, que no aparece en la informacion proporcionada.
- Los datos de Qwen3-1.3B y parte de Qwen3-400M no estan incluidos en el fragmento disponible.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de modelos base de investigacion conviene verificar el origen de los datos (FineWeb-Edu) y las condiciones de los checkpoints SFT/RLVR enlazados.
- Repositorio sin config.json raiz: para vLLM es necesario descargar por subcarpeta, como indica la model card.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad ni analisis de sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Coleccion HF SubPolar: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Repositorio GitHub: https://github.com/BellXP/subpolar
- Preprint PDF: https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Dataset de logs de campana: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints SFT: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Checkpoints RLVR: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
