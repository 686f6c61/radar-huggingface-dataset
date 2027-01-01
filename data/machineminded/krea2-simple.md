# MachineMinded/krea2-simple

## Resumen

krea2-simple es un paquete de flujo de trabajo (workflow) para ComfyUI que implementa una generacion texto-a-imagen en dos pasadas sobre el modelo base Krea/Krea-2, publicado por el usuario MachineMinded en Hugging Face. No es un modelo entrenado desde cero, sino una receta operativa: un fichero JSON de workflow de ComfyUI y un LoRA DMD de 4 pasos empaquetado sin modificaciones. El problema que resuelve es reproducir de forma sencilla un esquema de inferencia en dos etapas con un presupuesto de pasos muy reducido, algo relevante para quien quiera generar imagenes con baja latencia en ComfyUI sin ajustar manualmente el grafo.

La primera pasada procesa el prompt de texto y genera la imagen completa, decidiendo composicion, colores y contenido del encuadre. La segunda pasada realimenta esa imagen con un denoise de 0,07 y decodifica el resultado hacia la salida de previsualizacion; con ese nivel de denoise solo se refina el detalle y no se altera la composicion. El workflow exige el LoRA DMD de 4 pasos incluido (`4-steps-dmd-lora.safetensors`), ya que los conteos de pasos y los valores de denoise estan calibrados para ese horario de 4 pasos.

La relevancia actual es acotada: el repositorio tiene 0 descargas y 2 likes en el momento de la consulta, con un tamano de 0,9 GB y actualizacion el 1 de enero de 2027. Su interes practico esta en servir como plantilla reproducible para inferencia rapida de Krea-2 en ComfyUI, no como un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (flujo texto-a-imagen sobre el modelo base Krea/Krea-2; no se especifica la arquitectura del modelo base en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a un flujo texto-a-imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | krea-2-community-license (campo `license: other` en la model card) |
| Formato de pesos | safetensors (LoRA DMD de 4 pasos incluido); workflow en JSON de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura propia ni un proceso de entrenamiento. Se trata de un envoltorio de inferencia: un workflow de ComfyUI en dos pasadas sobre Krea/Krea-2, mas un LoRA DMD (Distribution Matching Distillation) de 4 pasos que reduce el numero de pasos de muestreo necesarios. La innovacion tecnica destacable es precisamente la combinacion de ese LoRA con el esquema de dos pasadas: la primera pasada fija la composicion y la segunda aplica un refinado de detalle con denoise 0,07, lo que permite mejorar la nitidez sin riesgo de deriva compositiva.

No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. El LoRA incluido fue creado por el usuario lodestones y procede de lodestones/Kroma, y se distribuye aqui sin cambios; el autor no aporta informacion sobre su dataset de entrenamiento ni sobre sus hiperparametros.

## Capacidades

- Generacion de imagenes a partir de prompts de texto mediante un flujo ComfyUI en dos pasadas.
- Refinado de detalle en una segunda pasada con denoise de 0,07, sin alterar la composicion fijada en la primera.
- Muestreo acelerado con el LoRA DMD de 4 pasos incluido, que define el horario de pasos y los valores de denoise del workflow.
- Integracion directa en ComfyUI mediante el fichero `krea2-t2i-four-step-two-pass.json` (Workflow → Open).
- Carga configurable del LoRA a traves del nodo LoRA loader del workflow, apuntando a `4-steps-dmd-lora.safetensors`.
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Prototipado rapido de imagenes en ComfyUI: el workflow permite lanzar una generacion completa con solo abrir el JSON, cargar el LoRA y escribir el prompt, lo que reduce la curva de configuracion del grafo para pruebas de concepto.
- Generacion de borradores con baja latencia: al usar un horario de 4 pasos con DMD, el coste de muestreo es bajo, adecuado para iterar prompts y descartar composiciones antes de un render de mayor calidad.
- Refinado de detalle controlado: la segunda pasada con denoise 0,07 sirve para mejorar la nitidez de una imagen ya compuesta sin cambiar el encuadre, util cuando se quiere pulir una salida sin regenerar desde cero.
- Automatizacion de pipelines de imagenes por lotes: el JSON de workflow puede lanzarse de forma programatica desde la API de ComfyUI para generar variantes de un mismo prompt en serie.
- Educacion y demostracion de tecnicas de destilacion: el paquete ilustra de forma concreta como un LoRA DMD de 4 pasos modifica el horario de muestreo y por que los valores de denoise deben ajustarse a ese horario.
- Base para experimentos comparativos: al estar el LoRA sin modificar y el workflow expuesto, sirve como linea base reproducible frente a otros esquemas de dos pasadas o a muestreos de mas pasos sobre Krea-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se aportan metricas de calidad de imagen (FID, CLIP score, preferencia humana) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo ocupa 0,9 GB, pero ese tamano corresponde al workflow y al LoRA, no al modelo base Krea/Krea-2, cuyos requisitos de memoria no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende enteramente de los requisitos del modelo base Krea/Krea-2, que no se especifican.
- Opciones de despliegue: ComfyUI es el unico entorno documentado, mediante el fichero de workflow `krea2-t2i-four-step-two-pass.json` y el nodo LoRA loader. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un flujo texto-a-imagen).
- Latencia y throughput estimados: no disponible; el uso de un LoRA DMD de 4 pasos sugiere un coste de muestreo reducido, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MachineMinded/krea2-simple | Workflow ComfyUI + LoRA sobre Krea-2 | No disponible | No aplica | krea-2-community-license | Hugging Face, 0 descargas y 2 likes |
| Krea/Krea-2 | Modelo base texto-a-imagen | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| lodestones/Kroma | Origen del LoRA DMD de 4 pasos | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto, rendimiento ni disponibilidad de alternativas de la misma categoria; los unicos modelos relacionados identificables en la informacion son el modelo base y el repositorio de origen del LoRA.

## Limitaciones y advertencias

- El workflow depende de forma obligatoria del LoRA DMD de 4 pasos: los conteos de pasos y los valores de denoise asumen ese horario, por lo que usarlo sin el LoRA o con otro LoRA produce resultados incorrectos.
- La segunda pasada con denoise 0,07 solo refina detalle; si la composicion de la primera pasada no es la deseada, no se corrige en la segunda.
- Sesgos conocidos: no disponible; no se documenta nada sobre sesgos del modelo base ni del LoRA.
- Riesgo de alucinacion y artefactos visuales: no disponible; no se aportan evaluaciones de calidad ni de fidelidad al prompt.
- Idiomas soportados: no disponible; no se especifica que lenguas entiende el modelo para los prompts.
- Restricciones de licencia: la licencia es krea-2-community-license, distinta de las licencias permisivas habituales; no se detallan en la informacion proporcionada las condiciones de uso comercial, por lo que deben revisarse en el texto completo de la licencia antes de un despliegue en produccion.
- El LoRA incluido procede de un tercero (lodestones/Kroma) y se distribuye sin cambios; sus condiciones de uso pueden estar sujetas a la licencia de su repositorio de origen.
- El repositorio es muy reciente y con adopcion practicamente nula (0 descargas, 2 likes), por lo que no hay evidencia de la comunidad sobre su estabilidad en produccion.
- No se documentan requisitos de hardware ni versiones minimas de ComfyUI, lo que anade incertidumbre al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/MachineMinded/krea2-simple
- Modelo base: https://huggingface.co/Krea/Krea-2
- Repositorio de origen del LoRA: https://huggingface.co/lodestones/Kroma
- Perfil del autor del LoRA: https://huggingface.co/lodestones
