# LiquidAI/LFM3-1.7B-DFlash2

## Resumen

LFM3-1.7B-DFlash2 es un modelo borrador (draft model) de decodificacion especulativa desarrollado por LiquidAI, disenado para acelerar la inferencia de su modelo objetivo LiquidAI/LFM3-1.7B. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica en una sola pasada, reduciendo la latencia sin degradar la calidad de la salida. Pertenece a la familia de borradores LFM3-DFlash2, que adapta la tecnica DFlash2 a la arquitectura LFM3.

El modelo cuenta con 338,8 millones de parametros en BF16 y un backbone de 5 capas de atencion completa con hidden_size de 2048, intermediate_size de 6144 y GQA (16 cabezas de atencion, 4 de key/value, head_dim de 128). Se condiciona en los estados ocultos del modelo objetivo en las capas 2, 6, 10, 18 y 22, y anade cabezas auxiliares: una convolucion dinamica local de bloque con 2 taps y un selector de candidatos de rango 256 que elige los 16 mejores candidatos por posicion.

Su relevancia actual radica en que permite ejecutar LFM3-1.7B en dispositivo (on-device) sobre Apple silicon mediante el backend Metal y sobre la NPU del Snapdragon 8 Elite Gen 5, con bloques de 15 tokens y verificacion en arbol por el modelo objetivo. La licencia es lfm1.0 (categoria "other" en el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas de atencion completa, condicionado en estados ocultos del modelo objetivo (capas 2, 6, 10, 18 y 22) |
| Parametros totales | 338.797.824 (338,8M en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (license: other en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador emplea un backbone de 5 capas de atencion completa con hidden_size=2048, intermediate_size=6144 con activacion SiLU/SwiGLU, GQA con num_attention_heads=16 y num_key_value_heads=4, head_dim=128. La innovacion principal es su condicionamiento sobre los estados ocultos del modelo objetivo LFM3-1.7B en las capas 2, 6, 10, 18 y 22, lo que le permite alinear sus predicciones con la representacion interna del modelo grande. Ademas, incorpora dos cabezas auxiliares: una convolucion dinamica local de bloque con 2 taps y un selector de candidatos de rango 256 que selecciona los 16 mejores candidatos por cada posicion borrador.

El mecanismo de decodificacion especulativa propone bloques de 15 tokens, cada uno con sus 16 mejores candidatos, y el modelo objetivo verifica el conjunto en una sola pasada de forward como un arbol de tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de destilacion o adaptacion de DFlash2 a LFM3 mas alla de la mencion a la adaptacion de la tecnica.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre LFM3-1.7B (bloques de 15 tokens con 16 candidatos por posicion).
- Verificacion en arbol por parte del modelo objetivo en una unica pasada de forward.
- Ejecucion on-device en Apple silicon mediante el backend Metal.
- Ejecucion en la NPU del Snapdragon 8 Elite Gen 5.
- Aceleracion de inferencia sin degradacion de calidad segun la model card.
- No es un modelo de proposito general: no genera texto de forma autonoma ni soporta tool calling, agentes o capacidades multilingues por si mismo.

## Casos de uso

- Aceleracion de inferencia en dispositivo (edge): desplegar LFM3-1.7B en portatiles Apple silicon o moviles con Snapdragon 8 Elite Gen 5 usando este borrador para reducir la latencia de generacion en Metal y NPU.
- Asistentes locales en tiempo real: en aplicaciones de chat o autocompletado que corren en el dispositivo, el borrador permite mantener la sensacion de respuesta inmediata sin depender de la nube.
- Reduccion de coste en servidores de inferencia: al aumentar el throughput de LFM3-1.7B mediante verificacion especulativa, disminuye el coste por token en despliegues con vLLM u otros motores compatibles.
- Pipelines de generacion de codigo de baja latencia: para autocompletado en IDE local, el borrador acelera la generacion de sugerencias cortas sobre el modelo objetivo.
- Sistemas de voz o agentes conversacionales en tiempo real: la menor latencia por token ayuda a cumplir presupuestos de respuesta en interacciones habladas.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: sirve como referencia para investigar el equilibrio entre tasa de aceptacion del borrador y velocidad final en arquitecturas LFM3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de tasa de aceptacion o speedup numerico del borrador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,68 GB en BF16 para los 338,8M de parametros del borrador; debe sumarse la memoria del modelo objetivo LFM3-1.7B (unos 3,4 GB en BF16).
- GPU recomendadas: no se especifican GPU de datacenter; el caso de uso declarado es Apple silicon (Metal) y la NPU del Snapdragon 8 Elite Gen 5.
- Cabe en GPU consumer: si, dado el tamano reducido del borrador; el limite real lo marca el modelo objetivo.
- Opciones de despliegue: no se detallan motores concretos en la informacion disponible; la model card menciona ejecucion on-device via Metal y NPU, y enlaza a la documentacion de decodificacion especulativa de LiquidAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DFlash2 | 338,8M | No disponible | Borrador de decodificacion especulativa para LFM3-1.7B | lfm1.0 | Hugging Face (LiquidAI) |
| LiquidAI/LFM3-1.7B | No disponible | No disponible | Modelo objetivo generativo | lfm1.0 | Hugging Face (LiquidAI) |
| Otros borradores de decodificacion especulativa | No disponible | No disponible | Borradores para modelos de otras familias | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoria (borradores especulativos para modelos de 1,7B) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a LiquidAI/LFM3-1.7B; no genera texto valido por si solo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: heredado del modelo objetivo; el borrador no corrige errores del modelo grande, solo propone candidatos que este verifica.
- Limitaciones de contexto o idioma: no disponible; la model card no detalla ventana de contexto ni idiomas.
- Restricciones de licencia: licencia lfm1.0 (categoria "other"); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Caveat para produccion: el rendimiento real depende de la tasa de aceptacion del borrador y del soporte de decodificacion especulativa en el motor de inferencia elegido; sin ese soporte, el modelo no aporta aceleracion.
- El numero de descargas es bajo (12) y el modelo es reciente (creado en diciembre de 2026), por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Coleccion de borradores LFM3: https://huggingface.co/collections/LiquidAI/lfm3-drafters-6b23ec765c7b18808ac4f99a
- Documentacion de decodificacion especulativa: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- Blog de LiquidAI sobre LFM3-DFlash2: https://www.liquid.ai/blog/lfm3-dflash2
- Consola de LiquidAI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Paper (referencia arXiv): arxiv:2612.00514
