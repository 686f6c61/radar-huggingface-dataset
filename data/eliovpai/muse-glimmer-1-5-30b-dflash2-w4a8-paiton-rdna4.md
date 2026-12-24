# EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4

## Resumen

EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 es una cuantizacion a 4 bits del drafter (modelo especulativo) de Muse-Glimmer-1.5-30B, publicado originalmente por Meta como `meta-models/Muse-Glimmer-1.5-30B-assistant`. Un drafter es una red pequena que propone los siguientes tokens de una generacion y que el modelo principal verifica en paralelo en un solo paso (decodificacion especulativa). Aqui las capas lineales del drafter se han cuantizado a INT4 con una escala de 16 bits por cada 128 pesos, mientras que convoluciones, normalizaciones y el selector de tokens permanecen en BF16 sin cambios. El autor declara explicitamente que no ha reentrenado los pesos y que no guarda relacion con Meta.

La relevancia de esta ficha es de infraestructura: es una pieza de despliegue optimizada para un unico GPU AMD RDNA4 (gfx1201) con la libreria Paiton y el plugin de vLLM del autor, disenada para ir acompanada de los pesos cuantizados del modelo grande (variantes W3A8 y W4A8, tambien publicadas por EliovpAI). El drafter **no puede responder por si solo**: solo propone tokens y el modelo principal decide cuales se aceptan. Con 5 capas y hasta 15 tokens propuestos por paso, el repo ocupa 1,6 GB y el autor reporta 4,04 tokens aceptados por paso frente a 3,97 del drafter original en BF16, diferencia que el propio autor califica de ruido estadistico.

La licencia es Apache 2.0, heredada del modelo original, con politica de uso adicional de Meta en `USAGE_POLICY.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter para decodificacion especulativa (tipo DFlash/Draft) sobre base Qwen3; 5 capas |
| Parametros totales | 1.459.663.104 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de conversacion (ve solo los ultimos 2.048 tokens, configuracion de Meta) |
| Tipos de cuantizacion | Lineales en INT4 (4 bits) con una escala de 16 bits cada 128 pesos; convoluciones, normas y selector de tokens en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta) |
| Formato de pesos | safetensors, libreria `paiton` |

Otros datos: tamano del repo 1,6 GB; hasta 15 tokens propuestos por paso; revision base `f8417c12`; etiquetas de hardware: AMD, ROCm, RDNA4, gfx1201; `inference: false` en la model card.

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de 5 capas, derivado de `meta-models/Muse-Glimmer-1.5-30B-assistant` (etiquetado como familia Qwen3 en el Hub). Su funcion es predecir hasta 15 tokens candidatos por paso de decodificacion, que el modelo grande valida en una sola pasada. La cuantizacion aplicada por EliovpAI afecta solo a las capas lineales (INT4 con escala 16-bit cada 128 pesos); el resto de componentes (convoluciones, normalizaciones, selector de tokens) se mantiene en BF16. No hay datos de entrenamiento, numero de tokens, composicion del dataset, metodos de ajuste (RLHF/DPO) ni innovaciones adicionales al margen de la decodificacion especulativa, por lo que esos apartados quedan como no disponibles.

El autor no reentreno los pesos: la ficha indica que los pesos solo han sido modificados por la cuantizacion. Tampoco se ejecutaron pruebas de seguridad. La medicion de tokens por paso (4,04 frente a 3,97 en BF16) se realizo a temperatura 1,0 con el modelo de 16 bits como modelo grande, antes de compilar los kernels para la RDNA4, y el propio autor advierte que el drafter vario un 4 % entre dos conjuntos de semillas, de modo que ambos valores son equivalentes dentro del ruido.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone hasta 15 tokens por paso.
- Verificacion delegada: no decide tokens finales; el modelo grande acepta o rechaza las propuestas.
- Vision basada en los ultimos 2.048 tokens de contexto de conversacion.
- No realiza tool calling, agentes, razonamiento multi-paso ni matematicas por si mismo.
- Capacidades multilingues: no disponibles.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Acelerar la inferencia de Muse-Glimmer-1.5-30B en un unico GPU AMD RDNA4 (gfx1201): emparejando este drafter con los pesos W4A8 o W3A8 del modelo grande mediante el plugin de Paiton para vLLM, se reduce el coste por token al aceptar varios tokens por paso.
- Despliegue en estaciones con Radeon R9700: el tamano de 1,6 GB permite anadir el drafter al presupuesto de VRAM junto a los pesos cuantizados del modelo grande en un solo dispositivo.
- Servicios de chat de baja latencia: el drafter solo necesita los ultimos 2.048 tokens, por lo que puede reutilizarse en sesiones multi-turno largas sin duplicar todo el contexto.
- Experimentacion con cuantizacion selectiva: mantiene en BF16 las capas sensibles (convoluciones, normas, selector) y cuantiza solo las lineales, un caso de estudio para pipelines de cuantizacion mixta.
- Integracion con vLLM sobre ROCm: sirve como componente en despliegues gestionados por el plugin `paiton-vllm-plugin` con soporte de decodificacion especulativa.
- Pruebas comparativas de rendimiento (tokens aceptados por paso): permite medir el impacto de cuantizar el drafter frente a la version BF16 original con la misma configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento reportado por el autor:

| Metrica | Valor |
|---|---|
| Tokens aceptados por paso (15 propuestos), drafter de Meta en 16 bits | 3,97 |
| Tokens aceptados por paso (15 propuestos), este drafter INT4 | 4,04 |
| Variacion del drafter entre conjuntos de semillas | 4 % |

Medido a temperatura 1,0 con el modelo de 16 bits como modelo grande, antes de construir los kernels para la R9700.

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 1,6 GB (pesos INT4 en safetensors), desconocida con precision por falta de datos de cargas y buffers; hay que sumar la VRAM de los pesos del modelo grande (W3A8 o W4A8).
- GPU objetivo: AMD RDNA4 (gfx1201), con la Radeon R9700 mencionada por el autor.
- No hay datos de compatibilidad con GPUs NVIDIA consumer.
- Despliegue: libreria Paiton y plugin de vLLM para ROCm del autor; otros runtimes (llama.cpp, Ollama, TGI) no estan documentados.
- Latencia y throughput del modelo completo: no disponibles; el unico dato es el ratio de tokens aceptados por paso (4,04 con 15 propuestos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 (esta ficha) | 1,46 B (metadatos Hub) | 2.048 tokens | INT4 lineal, BF16 en normas y convoluciones | Apache 2.0 | Hugging Face, libreria Paiton |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter original) | No disponible | 2.048 tokens | BF16 | Apache 2.0 | Hugging Face |
| EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 | No disponible | No disponible | W4A8 | Apache 2.0 | Hugging Face |
| EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 | No disponible | No disponible | W3A8 | Apache 2.0 | Hugging Face |

Rendimiento: solo se conoce la comparacion drafter BF16 (3,97 tokens/paso) frente a INT4 (4,04), equivalente dentro del ruido del 4 %.

## Limitaciones y advertencias

- No es un modelo autonomo: `inference: false`; solo funciona con el modelo grande correspondiente y su runtime compatible.
- Solo ve los ultimos 2.048 tokens: si la respuesta repite texto mas alla de esa ventana, se aceptan menos tokens.
- No se ejecutaron pruebas de seguridad: el autor lo indica expresamente.
- La medicion de rendimiento se hizo antes de compilar los kernels para la R9700 y sin control exhaustivo de semillas (variacion del 4 %).
- Licencia Apache 2.0 con politica de uso adicional de Meta (`USAGE_POLICY.md`); verificar sus restricciones para uso comercial en produccion.
- Sin datos de idiomas, benchmarks, latencias ni compatibilidad con GPUs NVIDIA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su madurez en produccion no esta demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Plugin de Paiton para vLLM (Muse-Glimmer-1.5-30B): https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Pesos W3A8: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Pesos W4A8: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
