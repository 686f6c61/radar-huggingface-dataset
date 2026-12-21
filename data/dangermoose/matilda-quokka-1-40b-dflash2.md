# dangermoose/Matilda-Quokka-1-40B-DFlash2

## Resumen

Matilda-Quokka-1-40B-DFlash2 es un modelo borrador (draft model) de decodificación especulativa DFlash 2 con ventana `W=8`, desarrollado por dangermoose como adaptación ligera del borrador `incoai/Qwen3.8-27B-DFlash2` para acelerar la inferencia del modelo objetivo `Maincode/Matilda-Quokka-1-40B` (40B). No es un modelo generativo autónomo: se usa junto al modelo objetivo para proponer tokens candidatos que este verifica en paralelo, reduciendo la latencia de generación.

El checkpoint tiene 5 capas en BF16 (1.924.404.480 parámetros, 3,8 GB en el repositorio) y toma taps de las capas `[5, 19, 33, 79, 93]` de un objetivo de 96 capas, con `block_size=8` y `mask_token_id=248070`. La adaptación consistió en reajustar `fc`/`hidden_norm` y aplicar un LoRA de rango 16 en las capas 2–4 (`q_proj`/`o_proj`), fusionado en un checkpoint independiente.

Su relevancia es práctica: en una Blackwell PRO 6000 con el objetivo en EXL3 a 5,0 bpw y visión activada, reporta 180,7 tok/s en código (4,03× de aceleración, τ=4,73) y 84,1 tok/s en prosa (1,89×, τ=2,33) con `C=1`. Es una primera adaptación de donante, con buen rendimiento en código y caída de profundidad más pronunciada en prosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DFlash 2 como draft model de decodificación especulativa (5 capas, BF16) |
| Parametros totales | 1.924.404.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; el objetivo se sirve en EXL3 a 5,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash 2 de 5 capas que actúa como draft model para el objetivo `Maincode/Matilda-Quokka-1-40B`. DFlash 2 es una familia de borradores para decodificación especulativa: el borrador propone bloques de tokens (aquí `block_size=8`, ventana `W=8`) y el modelo objetivo los verifica en una sola pasada. El borrador extrae representaciones de los taps `[5, 19, 33, 79, 93]` del objetivo de 96 capas y usa `mask_token_id=248070`.

No se entrenó desde cero: parte de `incoai/Qwen3.8-27B-DFlash2` (`015e7956`, espejo en `z-lab/Qwen3.8-27B-DFlash2`) y se adaptó mediante reajuste de `fc`/`hidden_norm` y un LoRA de rango 16 en las capas 2–4 (`q_proj`/`o_proj`), fusionado en el checkpoint final. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El autor indica que planea entrenar un borrador local desde cero sobre trayectorias de Quokka.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre el objetivo Matilda-Quokka-1-40B.
- Aceleración de inferencia en código (hasta 4,03× con `C=1` en la configuración medida) y en prosa (1,89×).
- Soporte de decodificación especulativa con `block_size=8` y ventana `W=8`.
- Verificación con paridad reportada: 0 errores de verificación especulativa, 0,000965 nats de KL media top-20 en 555 posiciones emparejadas, 3/3 coincidencias exactas en código y 4/4 Vision Gate PASS.
- No es un modelo autónomo: no se le debe usar sin el modelo objetivo correspondiente.
- Capacidades multilingües, tool calling, agentes, visión o modo thinking: no disponibles como capacidades propias del borrador.

## Casos de uso

- Servicio de código de baja latencia: desplegar el borrador junto a Matilda-Quokka-1-40B en EXL3 para reducir el tiempo por token en autocompletado y generación de código, donde el autor mide 180,7 tok/s con `C=1` y 653,7 tok/s con `C=8`.
- Generación de prosa en lotes: usar `C=8` con prompts de 96 tokens para obtener 357,8 tok/s en prosa, adecuado para pipelines de redacción por lotes donde el throughput importa más que la aceleración por petición.
- Servicio con visión activada: el borrador se validó con Vision Always ON y 4/4 Vision Gate PASS, por lo que puede usarse en despliegues del objetivo que procesan imágenes.
- Investigación en decodificación especulativa: sirve como referencia reproducible de adaptación de un borrador donante a un objetivo distinto mediante reajuste de `fc`/`hidden_norm` y LoRA fusionado.
- Evaluación de recetas de serving: combinado con la receta HyperFlare (`hughmadden/hyperflare-recipes@quokka-exl3`) para medir aceleración y paridad de verificación en Blackwell PRO 6000.
- Prototipado de inferencia en una sola GPU: el checkpoint de 3,8 GB en BF16 cabe junto al objetivo en una GPU profesional, lo que permite montar un servidor especulativo en un único nodo.

## Benchmarks y rendimiento

Mediciones del autor en 1× Blackwell PRO 6000 (`TP1`, 5,0 bpw, Vision Always ON):

| Escenario | Throughput | Aceleración | τ | Precisión |
|---|---|---|---|---|
| `C=1` Código | 180,7 tok/s | 4,03× | 4,73 | 53,8 % |
| `C=1` Prosa | 84,1 tok/s | 1,89× | 2,33 | 20,9 % |
| `C=8` (prompt 96 tokens) Código | 653,7 tok/s | No disponible | 4,36 | No disponible |
| `C=8` (prompt 96 tokens) Prosa | 357,8 tok/s | No disponible | 2,17 | No disponible |

Paridad de verificación: 0 errores de verificación especulativa; 0,000965 nats de KL media top-20 en 555 posiciones emparejadas; 3/3 exactas en código; 4/4 Vision Gate PASS.

## Requisitos de hardware

- VRAM del borrador: 3,6 GiB en BF16 (3,8 GB de repositorio), además de la VRAM del objetivo Matilda-Quokka-1-40B en EXL3 a 5,0 bpw.
- GPU medida: 1× NVIDIA Blackwell PRO 6000.
- GPU recomendadas: Blackwell PRO 6000 para las cifras publicadas; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos publicados; el borrador es pequeño, pero el objetivo de 40B en EXL3 condiciona el requisito total de VRAM.
- Opciones de despliegue: receta HyperFlare (`hughmadden/hyperflare-recipes@quokka-exl3`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 180,7 tok/s (código, `C=1`), 84,1 tok/s (prosa, `C=1`), 653,7 tok/s (código, `C=8`), 357,8 tok/s (prosa, `C=8`) en la configuración medida.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-DFlash2 | Borrador DFlash 2 para Matilda-Quokka-1-40B | 1.924.404.480 (5 capas, BF16) | No disponible | Apache 2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | Borrador donante para Qwen3.8-27B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | Espejo del borrador donante | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Maincode/Matilda-Quokka-1-40B | Modelo objetivo (no es borrador) | 40B (según nombre) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un borrador de primera pasada adaptado de un donante: el autor advierte de una caída de profundidad más pronunciada en prosa (precisión 20,9 % con `C=1` frente a 53,8 % en código).
- No es utilizable de forma autónoma; requiere el objetivo Matilda-Quokka-1-40B y la configuración de taps `[5, 19, 33, 79, 93]`, `num_target_layers=96`, `block_size=8` y `mask_token_id=248070`.
- Las cifras de rendimiento provienen de una única configuración (Blackwell PRO 6000, EXL3 5,0 bpw, Vision Always ON); no hay datos para otras GPU ni otras cuantizaciones.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni contexto máximo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- Licencia Apache 2.0, con atribución a Inco AI y z-lab (borrador donante) y a Maincode (modelo objetivo); las modificaciones deben documentarse al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-DFlash2
- Informe completo: https://turquoisebay.ai/share/quokka-exl3-sm120/
- Pesos EXL3 del objetivo: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-EXL3
- Receta HyperFlare: https://github.com/hughmadden/hyperflare-recipes/tree/quokka-exl3
- Modelo objetivo: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Borrador donante: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Espejo del donante: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
