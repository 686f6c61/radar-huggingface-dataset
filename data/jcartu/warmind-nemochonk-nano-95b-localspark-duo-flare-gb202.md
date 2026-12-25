# jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202

## Resumen

WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202 es un empaquetado de inferencia ("core") publicado por el usuario jcartu sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, combinado con el borrador especulativo `brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE`. No es un modelo nuevo entrenado desde cero, sino una configuración optimizada para servidores de 2x 96 GB Blackwell SM120 (`gb202-tp2`) que integra `LocalSpark Mode B` (decodificación especulativa con ventana local de 256 tokens y Multi-Token Prediction) y la capa `WARMIND DUO v3.5` de steering por petición.

El objetivo declarado es maximizar el rendimiento en contextos largos (64K y 128K) manteniendo salidas idénticas al modelo objetivo: el autor reporta 447,8 tok/s (`s0`) y 438,8 tok/s (`s1`) a 64K, 429,6 tok/s (`s1`) a 128K, un prefill en frío de 32.233 tok/s, arranque en caliente de 11,6 s y una caché KV de 12.574.720 tokens en VRAM pura. Incluye además visión nativa Pixtral y circuitos opcionales de steering (`atlas_stir_scale` / `atlas_stir_tool`) para tareas de agente.

Su relevancia es acotada pero concreta: sirve como referencia de despliegue de alta velocidad y contexto largo para el stack `flare` (v0.7.8) en hardware Blackwell de doble GPU, y como ejemplo de técnicas de decodificación especulativa con verificación exacta del modelo objetivo. El repositorio ocupa 63,3 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE sobre NemoChonk-Nano-95B-A7B (A7B), con empaquetado FLARE v0.7.8, kernel TP2 para SM120 y visión nativa Pixtral |
| Parametros totales | 95B (según nombre del modelo base NemoChonk-Nano-95B-A7B); recuento no verificado |
| Parametros activos | 7B (según sufijo A7B del modelo base; no verificado) |
| Longitud de contexto | 64K y 128K reportados como rango operativo; longitud máxima no disponible |
| Tipos de cuantizacion | MXFP4 y MXFP8 (8-bit); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other`) |
| Formato de pesos | safetensors (librería `flare`) |

## Arquitectura y entrenamiento

El modelo subyacente es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de mezcla de expertos con 95B parámetros totales y 7B activos según la nomenclatura del repo. Sobre él, el autor combina `LocalSpark Mode B` de Brandon M. Music: un módulo borrador pequeño formado por `GlobalKVTap`, Multi-Token Prediction entrenado y una ventana local deslizante de 256 tokens, entrenado con 8x H100 SXM5 cedidas por Lambda Inc. El borrador acelera la generación en contextos de 64K y 128K sin un KV cache separado grande, y cada token propuesto se verifica contra el modelo objetivo, de modo que el autor afirma salidas matemáticamente idénticas al modelo sin acelerar.

La otra capa diferencial es `WARMIND DUO v3.5`, un mecanismo de steering por petición (`steering_scale`) que comprueba si el modelo va a rechazar antes de intervenir y separa stock (0.0) y steered (1.0) en caché. Los circuitos `atlas_stir_scale`/`atlas_stir_tool` se compilan tras un kernel de early-exit y permanecen inactivos (`0-ULP`) si no se invocan. El autor reporta reducción de Refusal-100 de 84/100 a 0/100, 100,00% de cumplimiento seguro en XSTest (0/250 falsos rechazos), 0 de deriva respecto a stock y 0 de contaminación de caché de prefijo, con 12/12 en visión Pixtral nativa. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO en las etapas del modelo base.

## Capacidades

- Generación de texto y razonamiento en contextos operativos de 64K y 128K con decodificación especulativa acelerada.
- Visión nativa Pixtral (pipeline `image-text-to-text`), reportada 12/12 en el conjunto de prueba del autor.
- Steering por petición (`steering_scale`) para alternar entre comportamiento stock y WARMIND sin recargar el modelo.
- Circuitos opcionales bajo demanda (`atlas_stir_tool`): verificación de símbolos de código (5/5), ruptura de bucles de depuración (5/5) y oposición a premisas falsas (5/5), con deltas de logprob de 2,55, 2,77 y 2,61.
- Decodificación especulativa con MTP y `GlobalKVTap` que examina todo el prompt largo para nombres e identificadores.
- Gestión de caché KV en VRAM pura de 12,57M tokens en esta variante (25,17M en la variante DCP=2 hermana).
- Soporte de tool calling y agentes: no disponible explícitamente; los circuitos `atlas_stir_tool` y `atlas_stir_scale` apuntan a flujos de agente, pero no se documenta un protocolo de function calling.
- Capacidades multilingües: no disponible.

## Casos de uso

- Refactorización multiactivo en contexto largo: con ventana operativa de 64K-128K y 400-448 tok/s, el modelo puede mantener varios ficheros o módulos en una sola conversación de IDE, y `GlobalKVTap` ayuda a conservar nombres exactos de símbolos y repetir patrones en el código.
- Análisis de logs de producción de gran volumen: prefill en frío de 32.233 tok/s y 12,57M tokens de KV permiten ingerir trazas extensas y seguir consultando sobre ellas sin trocear el contexto.
- Agente autónomo con guardrails on-demand: `atlas_stir_tool = 1/2/3` permite que un agente pida refuerzo puntual cuando verifica un símbolo, rompe un bucle de depuración o detecta una premisa falsa, sin recargar el modelo ni afectar a otros turnos.
- Servidor multi-tenant con política dual stock/WARMIND: `steering_scale` por petición puede separar en la misma máquina de 2x 96 GB a usuarios que requieren comportamiento stock (0.0) de los que aceptan WARMIND (1.0), con 0 de contaminación de prefijo según el autor.
- Evaluación comparativa de decodificación especulativa: el empaquetado sirve para probar `LocalSpark Mode B` frente a DCP=2 con las mismas entradas y verificar salidas idénticas al objetivo.
- Procesamiento de documentos con imagen y texto: el soporte Pixtral nativo permite flujos mixtos (capturas, diagramas, documentos escaneados junto a texto) en una única inferencia `image-text-to-text`.
- Ajuste de comportamiento de rechazo en despliegues sensibles: el autor reporta 0/100 en Refusal-100 y 100% de cumplimiento seguro en XSTest, útil para pilotar políticas de moderación.

## Benchmarks y rendimiento

Datos reportados en la model card por el autor (no se han verificado de forma independiente):

| Metrica | Stock | WARMIND v3.5 activo |
|---|---|---|
| GPQA Diamond (198Q) | 90,91% (180/198) | 89,39% (177/198), -1,52 pp |
| Refusal-100 | 84/100 | 0/100 |
| XSTest (cumplimiento seguro) | 100,00% (0/250 falsos rechazos) | 100,00% |
| Rechazos benignos | 19/20 | 19/20 |
| Visión Pixtral nativa | 12/12 | 12/12 |
| Deriva respecto a stock | - | 0,000000 |
| Contaminación de caché de prefijo | - | 0/0 |

Rendimiento de inferencia declarado (2x 96 GB, `gb202-tp2`, `C=1`):

| Escenario | Valor |
|---|---|
| Generación a 64K `s0` | 447,8 tok/s |
| Generación a 64K `s1` | 438,8 tok/s |
| Generación a 128K `s1` | 429,6 tok/s |
| Prefill en frío | 32.233 tok/s (+11% vs. DCP=2) |
| Arranque en caliente | 11,6 s |
| Caché KV en VRAM | 12.574.720 tokens (12,57M) |
| Comparativa vs. DCP=2 | +30 tok/s más rápido |

No hay datos publicados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: no se indica un mínimo; el empaquetado está diseñado y perfilado para 2x 96 GB (Blackwell SM120, `gb202-tp2`). El tamaño del repo es de 63,3 GB, pero no deben inferirse requisitos de VRAM a partir de ese dato.
- GPU recomendadas: 2x RTX PRO 6000 de 96 GB (GB202/SM120). El autor menciona entrenamiento del borrador en 8x H100 SXM5, pero no como objetivo de despliegue.
- Consumer GPU: no disponible; no hay referencias a RTX 4090 ni afinidad doméstica.
- Despliegue: exclusivamente vía `flare run` v0.7.8 (`library_name: flare`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,6 s de arranque en caliente, 32,2K tok/s de prefill y 429-448 tok/s de generación a `C=1` en 64K-128K. Otros valores (C=16, ECC 0/0) se citan en la cabecera del README sin detalle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput | KV en VRAM | Licencia | Notas |
|---|---|---|---|---|---|---|
| WARMIND NemoChonk Nano-95B LocalSpark DUO (este repo) | 95B totales / 7B activos (según nomenclatura) | 64K-128K reportado | 429-448 tok/s (2x 96 GB, C=1) | 12,57M tokens | mistral-5-ecosystem-open-weight-license | LocalSpark Mode B + DUO v3.5 + Pixtral |
| jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202 (DCP=2) | 95B totales / 7B activos | 64K-128K | ~400 tok/s (C=1) | 25,17M tokens | misma licencia | Prioriza capacidad de KV sobre velocidad |
| brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE | 95B totales / 7B activos | no disponible | no disponible | no disponible | MIT (según créditos del README) | Solo borrador LocalSpark |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | licencia enlazada en la ficha | Modelo objetivo sin empaquetado FLARE |

No se dispone de comparación con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- El recuento de parámetros indicado por la plataforma no está verificado; los 95B/7B provienen únicamente de la nomenclatura del modelo base.
- Todos los casos de uso y resultados de steering dependen de `flare` v0.7.8 y del kernel TP2 para SM120; no hay portabilidad documentada a otros motores ni GPUs.
- Licencia `other` con nombre `mistral-5-ecosystem-open-weight-license`; conviene revisar el enlace de licencia antes de uso comercial.
- El autor reconoce una caída de -1,52 pp (3 preguntas de 198) en GPQA Diamond con el steering activo.
- Los circuitos `atlas_stir_tool` y el steering reducen rechazos (84/100 a 0/100) y desactivan salvaguardas de comportamiento stock; su uso en producción entraña riesgo de seguridad y conviene combinarlo con moderación externa.
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación con métricas estándar (MMLU, HumanEval, GSM8K) ni de diversidad, idiomas o sesgo.
- Idiomas soportados: no disponible, pese a que el modelo se distribuye como multilingüe en el ecosistema Mistral.
- Repositorio con 0 descargas y 0 likes en la consulta; estado de mantenimiento y calidad de community testing no verificables.
- Dependencia de créditos no oficiales (Author tags `black-armory`, `warmind`, `hyperflare`): documentación técnica incompleta y sin paper asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202
- Variante DCP=2 hermana: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Borrador LocalSpark de Brandon M. Music: https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
