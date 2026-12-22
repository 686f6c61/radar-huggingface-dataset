# maternion/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

`maternion/Qwen4-35B-A3B-DFlash2-GGUF` es un repositorio de cuantizaciones GGUF de un **modelo borrador (draft model)** para decodificacion especulativa, no un modelo de lenguaje autonomo. El borrador pertenece a la familia DFlash 2 de Inco AI, un drafter de difusion por bloques (block diffusion) afinado sobre `RadixArk/Qwen4-35B-A3B-Dflash2` con datos de contexto largo, y disenado para acelerar la inferencia del modelo objetivo `Qwen/Qwen4-35B-A3B`.

Su relevancia radica en que la decodificacion especulativa es una de las tecnicas mas extendidas para reducir la latencia de generacion en modelos grandes: el drafter propone varios tokens en paralelo y el modelo objetivo los verifica en una sola pasada, manteniendo la salida sin perdidas (el greedy coincide exactamente con el modelo objetivo y el muestreo preserva su distribucion). DFlash 2 predice un bloque completo de tokens en una unica pasada y conserva los mejores candidatos por posicion, con un selector ligero que traza una ruta coherente.

El repositorio contiene unicamente los pesos cuantizados del drafter (49 tensores de pesos mas 32 tensores F32, 395 millones de parametros segun metadatos del Hub, 1,8 GB de tamano total de repo), con variantes desde BF16 hasta Q4_K_M. Requiere un servidor de decodificacion especulativa compatible (llama.cpp con `--spec-type draft-dflash2` o SGLang) y el modelo objetivo Qwen4-35B-A3B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion drafter (modelo borrador para decodificacion especulativa) con convoluciones dinamicas de dos tomas en el backbone |
| Parametros totales | 395.158.784 (metadatos del Hub); 49 tensores de pesos + 32 tensores F32 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (afinado con datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | BF16 (16,00 bpw), Q8_0 (8,51 bpw), Q6_K (6,57 bpw), Q4_K_M (4,64 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusion por bloques para decodificacion especulativa. En lugar de generar tokens de uno en uno, predice un bloque completo en una sola pasada y mantiene los candidatos mas probables en cada posicion; un selector ligero recorre esos candidatos para construir una trayectoria coherente que el modelo objetivo verifica despues. El backbone incorpora convoluciones dinamicas de dos tomas (two-tap dynamic convolutions) para evitar la degradacion de la calidad del borrador hacia el final del bloque, un problema habitual en drafters paralelos.

El modelo fue afinado por Inco AI a partir de `RadixArk/Qwen4-35B-A3B-Dflash2` sobre datos de contexto largo, y esta pensado para emparejarse con `Qwen/Qwen4-35B-A3B`. La decodificacion es sin perdidas: en modo greedy la salida coincide exactamente con la del modelo objetivo y en muestreo se preserva su distribucion. No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO. El modelo original DFlash fue presentado en ICML 2026 (Chen, Liang y Liu).

## Capacidades

- Generacion de borradores de tokens en paralelo (bloques de hasta 7 tokens con `--spec-draft-n-max 7`) para acelerar la decodificacion de Qwen4-35B-A3B.
- Decodificacion especulativa sin perdidas: salida greedy identica al modelo objetivo y muestreo con la misma distribucion.
- Integracion con llama.cpp (`llama-server`) mediante `--spec-type draft-dflash2` y con servidores SGLang.
- Soporte de modo razonamiento (`--reasoning on`) heredado de la configuracion del modelo objetivo.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling ni agentes por si mismo y no tiene capacidades de vision o audio.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo y no se documentan en el repositorio).

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: desplegar Qwen4-35B-A3B junto al drafter Q4_K_M (0,24 GB) para reducir la latencia por token en servidores con GPU consumer o de gama media, donde el coste de memoria del borrador es despreciable frente al modelo objetivo.
- Servidores de chat de baja latencia: usar la variante Q8_0 o BF16 en entornos con VRAM holgada para maximizar la tasa de aceptacion del borrador y mejorar el throughput en conversaciones multi-turno.
- Despliegue con SGLang: integrar el drafter en pipelines SGLang que ya sirven Qwen4-35B-A3B, aprovechando el soporte nativo de decodificacion especulativa del servidor.
- Evaluacion comparativa de drafters: medir tasas de aceptacion y speedup de DFlash 2 frente a otros borradores (EAGLE, Medusa, drafters autoregresivos) sobre el mismo modelo objetivo, usando las distintas cuantizaciones para estudiar el compromiso calidad/memoria.
- Investigacion en decodificacion especulativa: reproducir los resultados de DFlash 2 en contexto largo con datos propios, ya que el modelo fue afinado especificamente sobre datos de contexto largo.
- Entornos con memoria limitada: emplear la cuantizacion Q4_K_M (4,64 bpw, 0,24 GB) cuando la VRAM es escasa y el modelo objetivo ya consume casi todo el presupuesto, aceptando una ligera perdida de tasa de aceptacion a cambio de caber en memoria.
- Pruebas locales en estaciones de trabajo: validar el pipeline completo (`llama-server` con `-md` y `--spec-type draft-dflash2`) antes de escalar a clusters, con la variante BF16 como referencia de maxima calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedups ni metricas de calidad para las distintas cuantizaciones; solo se documentan tamanos de fichero y bits por peso.

## Requisitos de hardware

- VRAM del drafter: 0,80 GB en BF16, 0,43 GB en Q8_0, 0,34 GB en Q6_K y 0,24 GB en Q4_K_M (tamanos de fichero; la VRAM real anade overhead del runtime).
- VRAM total: la del modelo objetivo Qwen4-35B-A3B (no disponible en esta informacion) mas el drafter; el borrador es una fraccion minima del total.
- GPU recomendadas: no disponibles para el modelo objetivo; el drafter en si cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin impacto apreciable.
- Cabe en GPU consumer: si, el drafter ocupa menos de 1 GB en todas sus variantes; la viabilidad depende del modelo objetivo.
- Opciones de despliegue: llama.cpp (`llama-server -m <target> -md <drafter> --spec-type draft-dflash2 --spec-draft-n-max 7 --reasoning on --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 0 --repeat-penalty 1`) y SGLang.
- Latencia y throughput: no disponibles; el speedup depende de la tasa de aceptacion del borrador y del modelo objetivo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de DFlash 2 ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| maternion/Qwen4-35B-A3B-DFlash2-GGUF | Drafter block-diffusion (speculative decoding) | 395 M | no disponible | Apache 2.0 | GGUF |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter block-diffusion (original) | no disponible | no disponible | no disponible | safetensors (presumible) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter base del fine-tuning | no disponible | no disponible | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B | Modelo objetivo (MoE, 35B totales / A3B activos) | 35 B (A3B) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse para generar texto sin el modelo objetivo Qwen4-35B-A3B y un servidor de decodificacion especulativa compatible.
- Solo funciona con el modelo objetivo para el que fue entrenado (Qwen4-35B-A3B); usarlo con otros modelos invalida la verificacion sin perdidas.
- El repositorio esta marcado con `inference: false` en la model card: no esta pensado para inferencia directa con transformers.
- Las cuantizaciones Q4_K_M y Q6_K pueden reducir la tasa de aceptacion del borrador respecto a BF16; no hay datos publicados del impacto.
- No se documentan sesgos, idiomas soportados ni comportamiento en dominios especificos; dependen del modelo objetivo.
- Riesgo de alucinacion: no aplica de forma directa al drafter (la verificacion del modelo objetivo garantiza la salida), pero si al modelo objetivo.
- Licencia Apache 2.0 permisiva para uso comercial, sin restricciones adicionales documentadas.
- El modelo es muy reciente (creado en diciembre de 2026) y tiene 0 descargas y 1 like en el Hub: no hay evidencia comunitaria de robustez en produccion.
- La longitud de contexto no esta publicada; aunque se menciona afinado con datos de contexto largo, no hay cifra verificable.

## Enlaces

- Hugging Face: https://huggingface.co/maternion/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base del fine-tuning (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
