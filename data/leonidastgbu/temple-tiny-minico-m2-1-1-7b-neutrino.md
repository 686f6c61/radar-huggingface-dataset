# LeonidasTGBU/Temple-Tiny-Minico-M2.1-1.7B-Neutrino

## Resumen

Temple-Tiny-Minico-M2.1-1.7B-Neutrino es un ajuste fino (fine-tune) del modelo Minico-M2.1-1.7B, publicado por el usuario LeonidasTGBU bajo el paraguas de la serie "Temple Models". Se distribuye como una variante cuantizada de 8 bits denominada SuperTern-v3.5 (vq4d_256) que reduce el peso de 3,501 GB en BF16 a 0,933 GB, una compresión de 3,75x con una similitud coseno media de 0,9475 respecto al modelo original.

El modelo esta etiquetado con rasgos de arquitectura y entrenamiento propios de la serie (lfm3, minico, runa-os, supertern-v3.5, engram-v2 y dflash_drafter). La model card reporta mejoras marginales en benchmarks de razonamiento y conocimiento comun (ARC-Challenge, PIQA) y una reduccion notable de la perdida en un conjunto de validacion SFT, ademas de una mejora en una metrica interna de "Engram" y en el error cuadratico medio de un modulo drafter.

Aunque el identificador del modelo indica 1,7B, los metadatos del Hub registran 640.967.424 parametros de pesos completos y un tamano de repositorio de 0,9 GB, coherente con la variante cuantizada a 8 bits. Es relevante ahora como ejemplo de compresion agresiva de un modelo pequeno con ajuste fino posterior y evaluacion comparativa antes/despues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: lfm3, minico, custom_code) |
| Parametros totales | 640.967.424 (metadatos del Hub); el nombre indica 1,7B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SuperTern-v3.5 vq4d_256, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura mas alla de las etiquetas lfm3, minico, engram-v2 y supertern-v3.5. LFM es la familia de transformers de Liquid AI, por lo que cabe esperar una arquitectura basada en transformer; sin embargo, la ficha no confirma configuracion de capas, atencion ni cabezas. El modelo parte de Mincofficial/Minico-M2.1-1.7B como base y se ha sometido a un ajuste fino SFT (se menciona el conjunto Riemann-8K-SFT) y a un proceso de cuantizacion SuperTern-v3.5 en formato vq4d_256.

Los datos reportados sobre entrenamiento son los siguientes: el NLL en Riemann-8K-SFT baja de 2,37204 a 1,86096, lo que indica que el fine-tune reduce la perdida en ese conjunto. Se menciona tambien un modulo engram-v2 con una L2 de 0,76057 (base) frente a 0,21614 (v1) y 437 aciertos frente a 0,73229 en version barajada, y un archivo dflash_drafter.pt cuyo MSE pasa de 3,12461 a 0,00019, lo que sugiere decodificacion especulativa con un drafter convergido. La cuantizacion reduce el peso de BF16 de 3,501 GB a 0,933 GB con una similitud coseno media de 0,9475.

## Capacidades

- Generacion de texto de proposito general, segun el pipeline no especificado del modelo base.
- Razonamiento y conocimiento comun, evaluado con ARC-Challenge y PIQA.
- Sentido comun y resolucion de tareas cotidianas, evaluado con WinoGrande.
- Ajuste fino orientado a SFT, con reduccion medible de NLL en el conjunto Riemann-8K-SFT.
- Modulo de decodificacion especulativa (dflash_drafter.pt) entrenado y convergido en la variante v1.
- Modulo engram-v2 activo, con comportamiento verificado frente a version barajada.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponible en la informacion.

## Casos de uso

- Despliegue en entornos con memoria limitada: el modelo pesa 0,933 GB en la variante vq4d_256, por lo que cabe en GPU de consumo modestas o incluso en CPU con cuantizaciones adicionales, ideal para prototipado y demos.
- Evaluacion de tecnicas de compresion: util como referencia para comparar el efecto de cuantizacion 8-bit SuperTern-v3.5 frente al original BF16 en benchmarks de razonamiento (ARC, PIQA, WinoGrande).
- Fine-tuning experimental con SFT: el modelo demuestra reduccion de NLL en Riemann-8K-SFT, por lo que sirve de punto de partida para experimentos de ajuste sobre tareas especificas con un coste de computo reducido.
- Investigacion en decodificacion especulativa: el archivo dflash_drafter.pt convergido permite estudiar el impacto de un drafter en la latencia de inferencia sobre un modelo de ~640M parametros.
- Sistemas de razonamiento ligero en el borde: tareas de clasificacion y respuesta a preguntas de conocimiento comun (ARC-Challenge, PIQA) en dispositivos con poca VRAM.
- Pruebas de integracion de codigo personalizado: al requerir custom_code, el modelo es adecuado para validar pipelines de carga de modelos con codigo remoto en entornos controlados.
- Educacion y experimentacion: su tamano reducido y licencia Apache-2.0 facilitan su uso en cursos y talleres de cuantizacion y fine-tuning.

## Benchmarks y rendimiento

Resultados reportados en la model card (antes: base Mincofficial/Minico-M2.1-1.7B; despues: variante v1):

| Benchmark / Metrica | Antes (Base) | Despues (v1) | Delta |
|---|---:|---:|---|
| ARC-Challenge (acc_norm) | 25,60 % | 26,11 % | +0,51 pp |
| PIQA (acc_norm) | 58,92 % | 59,03 % | +0,11 pp |
| WinoGrande (acc) | 55,09 % | 55,01 % | -0,08 pp (paridad) |
| Macro 3 benchmarks | 46,54 % | 46,72 % | +0,18 pp |
| Riemann-8K-SFT NLL (held-out) | 2,37204 | 1,86096 | -0,51108 NLL |
| Engram L2 visit-0 (on) | 0,76057 | 0,21614 | mejora estricta (437 aciertos, < 0,73229 barajado) |
| dflash_drafter.pt MSE | 3,12461 | 0,00019 | convergido |
| Tamano del peso | 3,501 GB (BF16) | 0,933 GB (vq4d_256) | 3,75x menor, cos medio 0,9475 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en la variante vq4d_256 (0,933 GB de pesos) mas overhead de contexto y activaciones; en BF16 el original pesa 3,501 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; GPU de consumo como RTX 3050, RTX 3060, RTX 4060, RTX 4090; tambien A100/H100 para despliegues de mayor volumen.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: no se especifican motores compatibles en la informacion disponible. Al usar custom_code y formato safetensors, sera necesario el codigo del repositorio; llama.cpp, vLLM, Ollama o TGI no aparecen confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Tamano de pesos |
|---|---|---|---|---|---|
| Temple-Tiny-Minico-M2.1-1.7B-Neutrino | 640,97 M (metadatos) | no disponible | Macro ARC/PIQA/WinoGrande 46,72 % | Apache-2.0 | 0,933 GB (vq4d_256) |
| Mincofficial/Minico-M2.1-1.7B (base) | no disponible | no disponible | Macro ARC/PIQA/WinoGrande 46,54 % | no disponible | 3,501 GB (BF16) |
| Otros modelos de ~640M-1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, unico dato disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no publica informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion inherente a un modelo pequeno (sub-1B efectivo segun metadatos) y con resultados de razonamiento moderados (ARC-Challenge ~26 %).
- La cuantizacion introduce una perdida de fidelidad (coseno medio 0,9475), con impacto en tareas sensibles a precision.
- WinoGrande empeora ligeramente (-0,08 pp), por lo que la mejora no es uniforme en todas las capacidades.
- Requiere custom_code, lo que implica ejecutar codigo remoto al cargar el modelo; revisar el codigo antes de usar en produccion.
- No se confirman capacidades de tool calling, agentes, vision ni audio.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la informacion; conviene verificar los terminos del modelo original antes de redistribuir.
- Discrepancia entre el nombre (1,7B) y los parametros registrados en el Hub (640.967.424): confirmar el tamano real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Minico-M2.1-1.7B-Neutrino
- Modelo base: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Paper, blog, repositorio y demos: no disponible.
