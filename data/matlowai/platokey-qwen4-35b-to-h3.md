# MATLOWAI/platokey-qwen4-35b-to-h3

## Resumen

PlatoKey (`Qwen4-35B → H3`) es un conjunto de adaptadores de proyeccion desarrollado por MATLOWAI que conecta el modelo de lenguaje `Qwen4-35B-A3B` con el espacio de condicionamiento del modelo de generacion de video y audio `MiniMax-H3`. Su proposito es sustituir el codificador de texto multimodal independiente `Qwen3-VL-32B` (17,45 GiB) por una proyeccion ligera de 50,28 MB (texto) o 78,84 MB (multimodal `Ref2VA`), reutilizando el cerebro ya cargado en memoria.

El paquete consta de tres ficheros `.safetensors` modulares: proyeccion de texto (`50,28 MB` BF16), vision (`21,02 MB` BF16) y sufijo multimodal (`7,54 MB` BF16). No actualiza pesos ni de `Qwen4-35B-A3B` ni del DiT de `MiniMax-H3`, y declara un delta nulo en texto puro al adjuntar los modulos visuales.

Se publica como investigacion activa en fase alpha (`v0.2-alpha`) bajo licencia Apache-2.0, orientada a pipelines de generacion de video con dialogo sincronizado y a la reduccion de huella de memoria en despliegues que ya tienen cargado `Qwen4-35B-A3B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyeccion sobre `Qwen4-35B-A3B` hacia el espacio Layer-50 de `MiniMax-H3` |
| Parametros totales | No disponible (tamano en disco: 50,28 MB texto, 78,84 MB multimodal) |
| Parametros activos | No disponible (modelo base `Qwen4-35B-A3B` de tipo MoE segun su nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PlatoKey no es un modelo generativo autonomo, sino un conjunto de modulos de proyeccion entrenados sobre representaciones congeladas de `Qwen4-35B-A3B`. El modulo de texto extrae los estados ocultos de las capas `[10, 19, 27, 34, 38, 39]` (concatenacion de 12.288 dimensiones) y los proyecta al espacio de 5.120 dimensiones de la capa 50 del DiT de `MiniMax-H3`. El token BOS en posicion 0 se trata por separado mediante una proyeccion de rango 64, con una similitud coseno reportada de 1,0000.

El modulo de vision toma `[ViT_merged, L19, L34, img_mean(L34), 2D_pos16]` (8.208 dimensiones) para los tokens visuales, junto con vectores aprendidos de inicio y fin de vision. El modulo de sufijo multimodal aplica un residual tras la etiqueta de fin de vision a lo largo de 6 capas. Ademas, el paquete incorpora un mecanismo de previsualizacion temprana `x0` en el paso 4 de 20 sin pasadas adicionales del DiT, usando un recorte de 5 filas de `TAEH3` (9,15 ms) y el ViT de `Qwen4` (11,5 ms), con una puerta de director reportada de 8/8 y AUROC 1,000.

No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Proyeccion de texto a condicionamiento de video y audio sincronizado para `MiniMax-H3`.
- Proyeccion multimodal `Ref2VA` (referencia a video y audio) con personajes vistos y no vistos.
- Fidelidad reportada del 99,5% respecto al codificador nativo CLIP y del 100% en dialogo hablado literal (12/12 en Observatory y 14/14 en Greenhouse).
- Previsualizacion temprana en el paso 4 de 20 con un coste aproximado de 21 ms y un ahorro de computo declarado de 5,0x.
- Integracion con el nodo `MAINodes_H3SurgicalRetake` para reedicion quirurgica en bucle cerrado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue propias de estos adaptadores.

## Casos de uso

- Generacion de video con dialogo sincronizado: el adaptador de texto proyecta las representaciones de `Qwen4-35B-A3B` al espacio de condicionamiento de `MiniMax-H3`, permitiendo generar clips con voz sincronizada sin cargar un codificador de texto adicional.
- Pipelines con memoria limitada: al sustituir un codificador de 17,45 GiB por 50,28 MB, se libera VRAM en entornos donde `Qwen4-35B-A3B` ya esta cargado y se necesita margen para el DiT y el decodificador de audio.
- Reedicion localizada de planos: el nodo `MAINodes_H3SurgicalRetake` en bucle cerrado permite modificar una region del video manteniendo el resto, con una selectividad de edicion reportada de 31,11x y SSIM de sala de 0,9992.
- Personajes de referencia no vistos: el modulo `PlatoKey-VL` permite condicionar la generacion con una imagen de referencia y una voz en seco, como en el ejemplo del pinguino archimago.
- Revision temprana de calidad: la previsualizacion `x0` en el paso 4 permite descartar generaciones defectuosas antes de completar los 20 pasos del DiT, con un ahorro de computo de 5,0x.
- Investigacion en puentes de espacio latente: los tres ficheros modulares sirven como base para experimentar con proyecciones entre modelos congelados sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos aportados por el autor son metricas internas de fidelidad y edicion:

| Metrica | Valor reportado |
|---|---|
| Fidelidad CLIP nativa | 99,5% |
| Dialogo hablado literal (Observatory) | 12/12 |
| Dialogo hablado literal (Greenhouse) | 14/14 |
| SSIM de sala tras reedicion | 0,9992 |
| Selectividad de edicion | 31,11x |
| Puerta de director | 8/8, AUROC 1,000 |
| Latencia de previsualizacion temprana | ~21 ms (9,15 ms TAEH3 + 11,5 ms ViT) |
| Ahorro de computo | 5,0x |

## Requisitos de hardware

- VRAM para los adaptadores: aproximadamente 50 MB en BF16 para texto y 79 MB para el paquete multimodal completo.
- Requisito dominante: el modelo base `Qwen4-35B-A3B` y el DiT de `MiniMax-H3`, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible. El ahorro de 17,45 GiB sugiere entornos con GPU de datacenter (A100, H100) o consumer de gama alta, pero no se especifica.
- Verificacion en CPU: la model card incluye un script de carga en CPU de los tres `.safetensors` para comprobar integridad y numero de parametros.
- Opciones de despliegue: libreria `custom`, integracion con `ComfyUI-MAINodes` y el repositorio `matlowai/KVDeck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta la latencia de la previsualizacion temprana (~21 ms); no hay datos de throughput de generacion completa.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoKey (`Qwen4-35B → H3`) | Adaptador de proyeccion texto/multimodal | 50,28-78,84 MB | No disponible | Apache-2.0 | Hugging Face (MATLOWAI) |
| PlatoEar (`MOSS-0.6B → Qwen4-35B`) | Adaptador de proyeccion de audio | 52 MB | No disponible | Apache-2.0 / MIT | Hugging Face (MATLOWAI) |
| Codificador nativo `Qwen3-VL-32B` | Codificador de texto multimodal | 17,45 GiB | No disponible | No disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativo con otros adaptadores de la misma categoria fuera de la familia `Plato*`.

## Limitaciones y advertencias

- Version alpha de investigacion (`v0.2-alpha`): no apta para produccion sin validacion propia.
- Depende de versiones concretas de `Qwen4-35B-A3B`, `MiniMax-H3` y del repositorio `KVDeck` (commit `a2a6e9f`); cambios en los modelos base pueden invalidar las proyecciones.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura idiomatica.
- Las metricas de fidelidad y edicion son autoinformadas por el autor y no han sido verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla restricciones adicionales derivadas de los modelos base.
- No se especifican requisitos de contexto ni compatibilidad con cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PlatoEar: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- KVDeck world memory: https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes
- Repositorio ComfyUI-MAINodes: https://github.com/matlowai/ComfyUI-MAINodes/tree/kvdeck-text-bricks
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Video de ejemplo (bucle cerrado): https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/step3_platos_key_v2_closed_loop_av.mp4
- Video de ejemplo (Ref2VA): https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/ref2va_penguin_platokey_1x3_av.mp4
