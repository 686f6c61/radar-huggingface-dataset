# beatapi/ltx-2.3-smooth-transition-lora

## Resumen

Se trata de un adaptador LoRA para el modelo de generacion de video `Lightricks/LTX-2.3`, publicado por el usuario `beatapi` y orientado a transiciones cinematograficas sin cortes entre escenas. El adaptador aprende a producir morphing de escena y movimientos de camara tipo "whip" en una sola toma, enlazando paisajes, estaciones, estados de luz o transformaciones de personaje. El repositorio incluye los pesos en formato safetensors (BF16, rango 32, 1.152 tensores, 372,15 MB) y un flujo de trabajo listo para importar en ComfyUI.

El modelo base `Lightricks/LTX-2.3` es un generador de video texto-a-video e imagen-a-video; este LoRA se aplica sobre el para sesgar la generacion hacia transiciones continuas en lugar de cortes duros. La ficha corresponde a un adaptador, no a un modelo fundacional completo: no tiene parametros propios mas alla del delta LoRA y su ventana de contexto (numero de frames) viene determinada por el modelo base.

Es relevante ahora porque permite a creadores y desarrolladores obtener transiciones de plano complejas con un disparador textual (`zhuanchang`) y una fuerza de LoRA ajustada (0,8-1,0), sin necesidad de reentrenar el modelo base. El uso recomendado es de 768x512 a 97 frames y 24 fps, 30 pasos y CFG 3,0 con el muestreador Euler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre el modelo base `Lightricks/LTX-2.3` (arquitectura del modelo base no disponible) |
| Parametros totales | 372,15 MB de pesos BF16 repartidos en 1.152 tensores; parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es un modelo MoE); el adaptador anade 1.152 tensores de bajo rango |
| Longitud de contexto | No disponible; las pruebas del autor usan 97 frames a 24 fps (aproximadamente 4 segundos) |
| Tipos de cuantizacion | Pesos publicados en BF16; cuantizaciones FP8/GGUF de este adaptador no disponibles |
| Idiomas soportados | No disponible (el modelo base trabaja sobre prompts de texto, principalmente en ingles en los ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`ltx2.3-transition.safetensors`), 372,15 MB, SHA-256 prefijo `ba420d6fefaf...` |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 32 sobre `Lightricks/LTX-2.3`, con 1.152 tensores almacenados en BF16. El autor no publica detalles sobre el algoritmo de entrenamiento (si fue LoRA estandar, DoRA, LyCORIS o similar), el dataset utilizado, el numero de pasos de entrenamiento ni el metodo de ajuste (RLHF/DPO no proceden en este tipo de adaptador de difusion). Tampoco se indica si se congelo el encoder de texto o el VAE del modelo base.

La finalidad del adaptador es la transicion continua de escena: el modelo aprende a interpolar visualmente entre dos escenas descritas en un mismo prompt (escena inicial, puente de camara y escena final) con la ayuda del disparador `zhuanchang`. El autor empaqueta los pesos con verificacion SHA-256 y aporta un flujo de ComfyUI (`workflow_comfyui.json`). No es una arquitectura nueva ni un modelo fundacional: es un delta de pesos que se aplica sobre LTX-2.3 en tiempo de inferencia.

## Capacidades

- Generacion de video imagen-a-video: usa una imagen clave inicial y un prompt continuo para producir la toma.
- Transiciones de escena sin cortes: morphing entre paisajes, cambios de estacion, cambios de luz y transformaciones de personaje.
- Movimientos de camara: "whip", dolly, tilt y push-in combinados con el puente de camara.
- Sujecion a un disparador textual (`zhuanchang`) y a un rango de fuerza de LoRA recomendado (0,8-1,0; 0,9 como valor equilibrado).
- Integracion en ComfyUI mediante el flujo de trabajo incluido.
- Compatibilidad con `diffusers` como libreria de referencia.
- No es un modelo de razonamiento ni de generacion de texto: no aplica el soporte de tool calling, agentes ni multi-step reasoning.
- Multilingue: los ejemplos del autor estan en ingles; no hay datos especificos de cobertura idiomatica.

## Casos de uso

- Publicidad de producto: obtener un plano de macro de un objeto (por ejemplo, un reloj) que se disuelve en un plano de uso en exteriores, en una sola toma continua, usando el disparador y un prompt Start → Bridge → End.
- Transiciones de paisaje para piezas audiovisuales: pasar de un bosque mojado al amanecer a una cima nevada bajo cielo despejado sin cortes, escribiendo explicitamente la escena inicial, el puente de camara y la escena final.
- Time-lapses urbanos con cambio de luz: combinar una calle soleada con una calle nocturna con reflejos neon usando el LoRA para interpolar la iluminacion y el estado del tiempo.
- Aperturas y cierres de video musical: generar un travelling continuo que atraviesa un puente de camara hacia una escena final distinta, pensado como plano de apertura o cierre.
- Prototipado de guiones graficos: producir bocetos de transicion en 768x512 y 97 frames a 24 fps para validar el montaje antes de renderizar en alta resolucion.
- Contenido para redes sociales: disponer de un flujo en ComfyUI que, a partir de una imagen clave y un prompt con el disparador, genera una toma de aproximadamente 4 segundos (97 frames a 24 fps) con transicion continua.
- Demos de flujo de trabajo en ComfyUI: usar el `workflow_comfyui.json` incluido para ensenar a otros usuarios el uso del adaptador y comparar fuerzas de LoRA (0,8 frente a 0,9 frente a 1,0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona ajustes recomendados de inferencia (30 pasos, CFG 3,0, muestreador Euler, 768x512, 97 frames a 24 fps, LoRA 0,8-1,0), no metricas cuantitativas de calidad o rendimiento.

## Requisitos de hardware

- El adaptador pesa 372,15 MB en BF16, pero el consumo real depende del modelo base `Lightricks/LTX-2.3`, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible para el modelo base en esta ficha. En el ejemplo del autor se propone una API en la nube (BeatAPI) para ejecutar modelos de video sin GPU local, aunque esa via no ejecuta este LoRA concreto.
- Cabeza en GPU de consumo: no disponible; los parametros del modelo base y la resolucion recomendada (768x512, 97 frames) exigen una GPU con VRAM suficiente para video difusion, cuyo minimo no se indica.
- Opciones de despliegue: ComfyUI (con `ltx2.3-transition.safetensors` en `ComfyUI/models/loras/` y el `workflow_comfyui.json` adjunto) y `diffusers` como libreria de referencia. vLLM, llama.cpp, Ollama y TGI no son aplicables a un modelo de difusion de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beatapi/ltx-2.3-smooth-transition-lora` | LoRA de transicion sobre LTX-2.3 | 372,15 MB (BF16, rango 32, 1.152 tensores) | 97 frames a 24 fps en los ejemplos del autor | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `joyfox/LTX-2.3-Transition-LORA` | Adaptador de transicion original sobre LTX-2.3 | No disponible | No disponible | No disponible en la informacion | Citado en la model card como origen del empaquetado |
| `Lightricks/LTX-2.3` | Modelo base de generacion de video | No disponible | No disponible | No disponible | Hugging Face como base del LoRA |

No se identifican en la informacion proporcionada otros adaptadores de transicion comparables, por lo que la comparativa se limita al modelo base y al adaptador original del que deriva este repositorio.

## Limitaciones y advertencias

- Se trata de un LoRA derivado y reempaquetado: el autor indica que el adaptador original es `joyfox/LTX-2.3-Transition-LORA`. Conviene verificar procedencia y trazabilidad antes de uso en produccion.
- Los prompts del autor estan en ingles; no hay datos sobre calidad con prompts en castellano u otros idiomas.
- Los ejemplos piden explicitamente una estructura de tres partes (escena inicial, puente de camara, escena final) y un disparador `zhuanchang` al final del prompt. Omitirlo o reordenarlo puede degradar el resultado.
- La duracion probada es de 97 frames a 24 fps (aproximadamente 4 segundos) a 768x512. No hay evidencia publicada de comportamiento a mayor resolucion o duracion.
- Riesgo de artefactos tipicos de difusion de video (parpadeo temporal, morphings con deformaciones anatomicas) en transiciones de personaje. No se publican evaluaciones cuantitativas.
- Licencia Apache-2.0 en el LoRA, pero la licencia del modelo base `Lightricks/LTX-2.3` no se detalla en esta ficha; revisar la licencia del modelo base es imprescindible para uso comercial.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta y no ha sido actualizado desde su creacion, por lo que no hay evidencia de uso ni de mantenimiento comunitario.
- La model card incluye codigo y enlaces promocionales a una API de pago de terceros (BeatAPI) que no ejecuta este LoRA: no deben confundirse con requisitos ni con documentacion tecnica del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/ltx-2.3-smooth-transition-lora
- Modelo base: Lightricks/LTX-2.3 (referenciado en los metadatos del repositorio)
- Adaptador original citado: joyfox/LTX-2.3-Transition-LORA (referenciado en la model card)
- API de terceros mencionada en la model card (no ejecuta este LoRA): https://beatapi.io/seedance-2.6-api y https://beatapi.io/kling-4.5-api
- Panel de claves de la API mencionada: https://beatapi.io/dashboard/apikeys
