# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v1 es un ajuste fino de pesos (weight-only) del modelo Qwen/Qwen4-35B-A3B, desarrollado por Cold-Serve Labs, un laboratorio independiente de IA open-weight. El objetivo concreto del modelo es corregir las fugas de tokens entre idiomas que presenta el modelo base: emisiones de caracteres chinos o hangul en respuestas en aleman, frances y japones, asi como mezclas de tokens en ingles dentro de texto en otros idiomas. El ajuste no introduce enmascaramiento de tokens en tiempo de ejecucion.

El modelo mantiene intactos los expertos MoE enrutados del checkpoint GSQ-RCO original de ISTA-DASLab (690 tensores verificados como identicos bit a bit por SHA-256), incluida la tabla n-gram PLE de 20,5B de parametros, el embedding de tokens en BF16 residente en CPU y la cabeza de decodificacion especulativa MTP en la capa blk.40. Solo se fusionan 221 tensores adaptados mediante un LoRA PEFT de 110,94 MiB.

Esta ficha cubre la variante GGUF de baja VRAM con cuantizacion no uniforme GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S), pensada para GPUs de consumo. El autor advierte de que esta version ha sido superada por Ungarbled-v2, que reduce las fugas multilingues del 64,0% al 9,1% verificado, y recomienda migrar a v2 para nuevos usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con MTP (multi-token prediction) y tabla PLE n-gram |
| Parametros totales | 20.480.458.752 (segun safetensors del base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS (recomendada), GSQ-RCO-IQ3_S; tabla n-gram en Q8_0 y BF16 |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh (entrenado para corregir de/fr/ja, con mejora zero-shot en pl/nl) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 2 ficheros), LoRA PEFT en safetensors, tabla n-gram GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora una cabeza de prediccion multi-token (MTP) en la capa blk.40, utilizada para decodificacion especulativa integrada, y una tabla PLE (probablemente n-gram embedding) de 20,5B de parametros compartida entre las cuantizaciones. El ajuste Ungarbled-v1 se aplica como un LoRA PEFT de 110,94 MiB sobre 251 modulos: 250 proyecciones del cuerpo no-expertas fusionadas en F16 y la cabeza de salida (lm_head) fusionada en F32 para preservar el delta quirurgico rel_delta = 7.2e-4 con correlacion rho = 1.000000.

El entrenamiento se centra en corregir fugas de tokens cross-script (chino/hangul) y same-script (ingles dentro de otros idiomas) en aleman, frances y japones, con generalizacion zero-shot a polaco y neerlandes. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica principal es la preservacion bit a bit de los expertos MoE enrutados y del resto de tensores no adaptados, verificada mediante SHA-256, junto con la fusion selectiva en F16/F32 para evitar perdida de redondeo.

## Capacidades

- Generacion de texto multilingue con salida limpia en aleman, frances, japones, polaco y neerlandes, sin fugas de caracteres chinos o hangul.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no evaluados especificamente en la informacion disponible).
- Decodificacion especulativa integrada mediante la cabeza MTP de la capa blk.40, que acelera la generacion.
- Soporte de cuantizacion de baja VRAM con recuperacion del 97,7-99,6% respecto al checkpoint GSQ-RCO original.
- Capacidad de ejecucion con el embedding de tokens en CPU (BF16, 1,02 GiB) para liberar VRAM.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking (etiquetas think): mencionado indirectamente en las pruebas de fugas con ajuste Thinking-HIGH, pero sin detalle de implementacion.

## Casos de uso

- Generacion de contenido en aleman para marketing y documentacion: el modelo elimina las fugas de caracteres chinos que el base produce, lo que lo hace adecuado para textos publicos en aleman sin revision manual de script.
- Localizacion al frances en pipelines de traduccion automatica: la correccion same-script reduce la aparicion de tokens en ingles dentro de frases francesas, mejorando la calidad percibida en produccion.
- Asistencia conversacional en japones: con presence_penalty=0.0, la densidad de fugas japonesas cae drasticamente (de 0,56 a 7,77 palabras por 1k con penalty 1.5), lo que permite desplegar chatbots en japones con menos postprocesado.
- Procesamiento de documentos en polaco y neerlandes: aunque el ajuste se entreno para de/fr/ja, las mejoras zero-shot en pl/nl permiten usar el modelo en estos idiomas sin un fine-tuning adicional.
- Despliegue en GPUs de consumo para inferencia local: las cuantizaciones IQ3_XXS (~16,7 GiB de VRAM) e IQ3_S (~17,6 GiB) caben en GPUs de 24 GB como la RTX 4090, con la tabla n-gram en CPU.
- Investigacion sobre mitigacion de fugas multilingues: el modelo sirve como referencia reproducible (checksums SHA-256 preservados) para estudiar tecnicas de ajuste weight-only sin enmascaramiento en runtime.
- Generacion de codigo y razonamiento tecnico en entornos multilingues: al heredar las capacidades del base, puede usarse en asistentes de programacion que operen en varios idiomas europeos y asiaticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento proporcionados son metricas de fidelidad de cuantizacion y de fugas multilingues:

| Metrica | Q2_K_XL | IQ3_XXS | IQ3_S |
|---|---|---|---|
| Tamano shard 1 | 16,74 GiB | 17,70 GiB | 18,64 GiB |
| VRAM estimada GPU | ~15,7 GiB | ~16,7 GiB | ~17,6 GiB |
| Recuperacion base GSQ-RCO | 97,7% | 99,6% | 99,1% |
| rho cuerpo (min / media) | 0,9860 / 0,9976 | 0,9860 / 0,9976 | 0,9860 / 0,9976 |
| rho lm_head | 1,0000 | 1,0000 | 1,0000 |

Datos de fugas (Stress20, Think-OFF, n=20 por idioma): con presence_penalty=1.5 la tasa de fuga en aleman sube del 25% al 70% (2,85x densidad) y la densidad japonesa se multiplica por 13,8. La version v2 reduce las fugas multilingues del 64,0% al 9,1% verificado (15,2% sin filtrar) con 0,0% de fugas cross-script chino/coreano.

## Requisitos de hardware

- VRAM estimada: ~15,7 GiB (Q2_K_XL), ~16,7 GiB (IQ3_XXS), ~17,6 GiB (IQ3_S), asumiendo token_embd en CPU.
- La tabla n-gram PLE (20,27 GiB en Q8_0) se mapea en CPU sin consumir VRAM; existe alternativa BF16 de 38,15 GiB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) para mayor margen; GPUs de 16 GB no son suficientes para IQ3_XXS con margen.
- Cabe en GPUs de consumo de 24 GB con las tres cuantizaciones; Q2_K_XL se acerca al limite de 16 GB.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF y MTP), Ollama y LM Studio (requieren configurar presence_penalty=0.0); vLLM y TGI no soportan GGUF de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP integrada deberia mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1 (este) | 20,48B (nominal 35B-A3B) | no disponible | Apache-2.0 | GGUF, LoRA | Corrige fugas multilingues, cuantizacion GSQ-RCO |
| Qwen4-35B-A3B-Ungarbled-v2 | 20,48B | no disponible | Apache-2.0 | GGUF, LoRA | Sucesor recomendado; fugas reducidas al 9,1% |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 20,48B | no disponible | Apache-2.0 | GGUF | Base sin correccion de fugas |
| Qwen/Qwen4-35B-A3B | 20,48B | no disponible | Apache-2.0 | safetensors | Modelo original sin ajuste |

## Limitaciones y advertencias

- Version superada: el autor recomienda migrar a Ungarbled-v2, que reduce las fugas del 64,0% al 9,1% verificado; v1 se mantiene solo por reproducibilidad.
- Requiere presence_penalty=0.0 de forma obligatoria; el preset oficial de Qwen4 (1.5) multiplica las fugas por 2,85 en aleman y 13,8 en japones.
- Riesgo de alucinacion inherente al modelo base, no evaluado ni mitigado en la informacion disponible.
- Las capacidades de tool calling, agentes y contexto largo no estan documentadas para esta variante.
- La correccion se valido en de/fr/ja; las mejoras en pl/nl son zero-shot y no estan cuantificadas con detalle.
- El ajuste es weight-only y no incluye enmascaramiento en runtime, por lo que persisten fugas residuales (hasta el 64,0% en v1 segun la comparativa del autor).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos GSQ-RCO de ISTA-DASLab deben respetar sus propias condiciones.
- El despliegue en vLLM o TGI no esta soportado de forma nativa para GGUF segun la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GSQ-RCO-GGUF
- Version v2 GGUF GSQ-RCO: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Version v2 GGUF estandar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- LoRA v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- GGUF v1 estandar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- Base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA German Fix: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigacion Cold-Serve Labs: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
