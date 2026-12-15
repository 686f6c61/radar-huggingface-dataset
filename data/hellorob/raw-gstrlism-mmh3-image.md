# hellorob/raw-gstrlism-mmh3-image

## Resumen

`hellorob/raw-gstrlism-mmh3-image` es un LoRA de estilo para el modelo de generacion de imagen MiniMax-H3-Image, publicado por el usuario hellorob en Hugging Face. El adaptador aplica un estilo pictorico concreto: pincelada gestual y seca sobre fondos oscuros, con acentos en rojo, negro y blanco. No es un modelo completo, sino un adaptador de bajo rango (rank 32) que se carga sobre el modelo base `Comfy-Org/MiniMax-H3-Image`.

El LoRA se entreno con la herramienta ai-toolkit sobre 71 imagenes, con una tasa de aprendizaje de 1e-4 y 3.000 pasos, y se distribuyen dos checkpoints (paso 1250 y paso 1750). Su relevancia es acotada: se trata de un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para flujos de trabajo en ComfyUI con el modelo base destilado.

El repositorio ocupa 0,6 GB y contiene unicamente los pesos del adaptador en formato safetensors. La licencia hereda la MiniMax H3 Image Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3-Image; rank 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos safetensors del adaptador) |
| Idiomas soportados | no disponible (prompts en texto; el autor no declara idiomas) |
| Licencia | minimax-h3-image-community-license (hereda del modelo base) |
| Formato de pesos | safetensors (`raw-gstrlism-mmh3-image_1250.safetensors`, `raw-gstrlism-mmh3-image_1750.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de estilo, no de un modelo generativo completo. El adaptador se aplica sobre el modelo base MiniMax-H3-Image, que es un modelo de difusion text-to-image destilado para inferencia en pocos pasos. El LoRA tiene rango 32 y se entreno con ai-toolkit sobre un conjunto de 71 imagenes, con learning rate 1e-4 y 3.000 pasos totales. El autor conserva dos checkpoints intermedios: el de 1250 pasos, con mejor seguimiento de prompt y estilo mas limpio, y el de 1750 pasos, con textura mas marcada, encuadres mas cerrados y menos detalle.

La integracion en ComfyUI se realiza insertando un nodo `LoraLoaderModelOnly` despues del `UNETLoader` en el grafo estandar de text-to-image de H3 Image. Los parametros de muestreo estan fijados por el modelo base destilado: 6 pasos, CFG 1.0 y sampler `euler` con scheduler `simple`. El autor advierte de que el prompt debe pedir explicitamente una pintura; una frase corta sin terminos pictoricos permanece fotografica aunque el LoRA este cargado. El trigger `raw gstrlism painting` al final del prompt activa el estilo, igual que la simple palabra `painting` o una descripcion de pintura (pinceladas, paleta, pincel seco). La cadena `raw gstrlism` por si sola no lo activa. Bajar la fuerza del LoRA a 0,6-0,8 conserva mejor la paleta propia del prompt.

## Capacidades

- Generacion de imagenes text-to-image con estilo pictorico gestual sobre fondos oscuros.
- Aplicacion de una paleta concreta con acentos en rojo, negro y blanco.
- Control de intensidad del estilo mediante la fuerza del LoRA (0,6-0,8 para mezclar con la paleta del prompt).
- Dos variantes de checkpoint con compromisos distintos entre seguimiento de prompt y textura.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Ilustracion editorial de estilo pictorico: generar imagenes de acompanamiento para articulos con una estetica de pincelada seca y paleta oscura, usando el checkpoint 1250 para mejor adherencia al prompt.
- Exploracion de estilo en ComfyUI: prototipar variaciones de una misma escena con fuerza de LoRA entre 0,6 y 0,8 para comparar cuanto estilo se impone frente a la paleta original del prompt.
- Series visuales coherentes: producir un conjunto de imagenes con identidad estetica uniforme para portadas, carteles o fondos, aprovechando que el LoRA fija paleta y textura.
- Pruebas de concepto de arte generativo: evaluar el comportamiento de un LoRA de estilo sobre un modelo destilado de 6 pasos en pipelines de investigacion de difusion.
- Generacion de texturas para diseno grafico: usar el checkpoint 1750, con textura mas marcada y encuadres cerrados, para fondos y superficies de diseno.
- Educacion y demostracion tecnica: ilustrar en talleres o documentacion como se entrena e integra un LoRA de estilo con ai-toolkit y ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base MiniMax-H3-Image, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo documentado por el autor con `UNETLoader` y `LoraLoaderModelOnly`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo text-to-image.
- Latencia y throughput estimados: no disponibles; el modelo base destilado usa 6 pasos, CFG 1.0, sampler `euler` y scheduler `simple`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de estilo para MiniMax-H3-Image ni modelos comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El LoRA no activa el estilo si el prompt no menciona pintura; sin terminos pictoricos la salida permanece fotografica.
- La cadena `raw gstrlism` por si sola no funciona como trigger; hace falta `raw gstrlism painting`, la palabra `painting` o una descripcion de pintura.
- El checkpoint 1750 presenta menos detalle y encuadres mas cerrados que el 1250.
- El conjunto de entrenamiento es pequeno (71 imagenes), lo que puede limitar la generalizacion a escenas o composiciones alejadas de las de entrenamiento.
- Licencia heredada de MiniMax H3 Image Community License; las restricciones de uso comercial deben consultarse en la pagina del modelo base.
- El autor no declara idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion visual y de artefactos propio de los modelos de difusion; no se documenta ninguna evaluacion al respecto.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hellorob/raw-gstrlism-mmh3-image
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- ai-toolkit: https://github.com/ostris/ai-toolkit
