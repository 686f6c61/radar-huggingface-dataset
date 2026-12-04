# AnWoj/flux3-klein-identity-v1

## Resumen

FLUX 3 Image Klein – identity LoRA v1 es un adaptador LoRA de rango 16 desarrollado por el usuario AnWoj sobre el modelo base black-forest-labs/flux-3-image-klein-base. Su proposito concreto es preservar la identidad facial de una persona a partir de dos fotografias de referencia y trasladarla a una escena nueva descrita mediante prompt, manteniendo rasgos faciales, tono de piel y cabello, y permitiendo variar escena, pose, vestimenta e iluminacion.

No se trata de un modelo de lenguaje ni de un generador completo, sino de un adaptador de bajo rango (fichero safetensors de aproximadamente 0,1 GB) que se aplica sobre el modelo de difusion de imagenes FLUX 3 Image Klein en su variante Base. Resuelve el problema clasico de consistencia de personaje en generacion de imagenes: mantener la misma cara entre generaciones sin reentrenar el modelo completo, algo relevante para produccion de contenido serializado, avatares y campanas con personajes recurrentes.

El adaptador es muy reciente (publicado el 29 de noviembre de 2026), no registra descargas ni likes, y su autor advierte que fue entrenado sobre la variante Base y que su comportamiento sobre el modelo Klein destilado no ha sido probado. La licencia aplicable es la FLUX Kommunity License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de imagenes FLUX 3 Image Klein Base |
| Parametros totales | no disponible (el adaptador ocupa aproximadamente 0,1 GB en safetensors; rango 16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de contexto textual definida) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponible (los prompts se redactan en ingles segun la plantilla del autor; el modelo base puede aceptar otros idiomas, sin confirmacion) |
| Licencia | FLUX Kommunity License (license: other, license_name: flux-kommunity-license) |
| Formato de pesos | safetensors (fichero flux3_klein_identity_v1.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 16 con escala 1.0, pensado para inyectarse en las capas del modelo base FLUX 3 Image Klein Base. No se especifica en la informacion disponible sobre que modulos exactos del transformer de difusion se aplican las matrices de bajo rango, ni el numero de pasos de entrenamiento, el tamano del dataset de identidad ni la composicion de las imagenes de entrenamiento. El autor indica que el entrenamiento se realizo con buckets de 1024 px (por ejemplo 864x1216, alrededor de 1 MP de salida).

No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de difusion. La innovacion principal es funcional mas que arquitectonica: el adaptador aprende a explotar dos imagenes de referencia simultaneas para condicionar la identidad del sujeto generado, mediante una plantilla de prompt que instruye explicitamente a conservar cara, rasgos, tono de piel y cabello. El autor advierte que el adaptador fue entrenado sobre la variante Base y que su comportamiento sobre el modelo Klein destilado no ha sido verificado.

## Capacidades

- Generacion de imagenes condicionada por identidad: toma dos fotografias de la misma persona como primera y segunda imagen de referencia y genera una escena nueva manteniendo el rostro.
- Control explicito de atributos: la plantilla de prompt permite fijar genero (man, woman, boy, girl) y describir escena, pose, vestimenta e iluminacion.
- Preservacion de rasgos faciales, tono de piel y cabello segun las instrucciones del autor.
- Salida de aproximadamente 1 MP, entrenado en buckets de 1024 px (por ejemplo 864x1216).
- Muestreo recomendado por el autor: 50 pasos con guidance 3.5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas; la plantilla de prompt esta en ingles.
- No se documentan capacidades de vision general, audio ni modo de razonamiento.

## Casos de uso

- Produccion de contenido serializado con personaje recurrente: aplicar el LoRA sobre FLUX 3 Image Klein Base para generar ilustraciones de un mismo personaje en escenas distintas (capitulos, portadas, merchandising) manteniendo la cara consistente a partir de dos fotos de referencia.
- Avatares y retratos profesionales: generar variaciones de un retrato corporativo con fondos, vestuario e iluminacion distintos sin perder la identidad del sujeto, usando 50 pasos y guidance 3.5.
- Campanas de marca con embajador fijo: crear piezas graficas del mismo rostro en multiples localizaciones y epocas del ano, reduciendo la necesidad de sesiones fotograficas adicionales.
- Prototipado de personajes para narrativa visual: escritores y disenadores pueden explorar poses y escenarios de un personaje definido con dos imagenes de referencia antes de encargar arte final.
- Pruebas de vestuario y estilismo virtuales: mantener la identidad del cliente y variar ropa, iluminacion y escena para previsualizar looks.
- Investigacion sobre consistencia de identidad en difusion: servir como punto de partida reproducible (rango 16, escala 1.0, plantilla de prompt publicada) para comparar tecnicas de preservacion de identidad.
- Generacion de material para videojuegos o ficcion interactiva: producir retratos y variantes de un mismo personaje con coherencia facial entre assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de similitud de identidad (por ejemplo, distancia coseno con FaceNet o ArcFace), FID, CLIP score ni comparaciones con otros adaptadores de identidad.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB en safetensors; el requisito real de VRAM lo determina el modelo base FLUX 3 Image Klein, cuyas especificaciones no se detallan en la informacion proporcionada.
- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador anade una sobrecarga marginal sobre los pesos del modelo completo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Como referencia general para modelos de difusion de imagen de esta familia, se suele requerir VRAM de gama alta, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas; el adaptador es un safetensors que debe cargarse en el pipeline del modelo base (por ejemplo, via Diffusers o ComfyUI, sin confirmacion del autor).
- Latencia y throughput: no disponibles; el autor solo especifica 50 pasos de muestreo con guidance 3.5 y salida de aproximadamente 1 MP.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnWoj/flux3-klein-identity-v1 | LoRA de identidad sobre FLUX 3 Image Klein Base | rango 16, ~0,1 GB | no aplica | FLUX Kommunity License | Hugging Face, 0 descargas |
| black-forest-labs/flux-3-image-klein-base | Modelo base de difusion de imagen | no disponible | no aplica | FLUX Kommunity License | Hugging Face (modelo base referenciado) |
| Adaptadores de identidad genericos (IP-Adapter, LoRA de personaje) | Adaptadores de identidad | no disponible | no aplica | variable | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de identidad, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo muy reciente y sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia independiente de su calidad.
- Entrenado sobre FLUX 3 Image Klein Base; el autor declara que el comportamiento sobre el modelo Klein destilado no ha sido probado.
- Requiere exactamente dos imagenes de referencia de la misma persona; el rendimiento con una sola referencia o con referencias inconsistentes no esta documentado.
- La plantilla de prompt esta en ingles y exige una estructura concreta; desviarse de ella puede degradar la preservacion de identidad.
- Riesgo de alucinacion visual y de deriva de identidad en escenas, poses o iluminaciones muy alejadas de las referencias; no se han publicado metricas de similitud facial.
- Posibles sesgos heredados del modelo base FLUX 3 Image Klein en cuanto a representacion demografica, estetica y estilo; no documentados por el autor.
- Licencia FLUX Kommunity License: es una licencia "other" que impone restricciones adicionales; cualquier uso comercial debe verificarse contra el texto original antes de desplegar en produccion.
- El adaptador es un derivado del modelo base; la redistribucion y el uso deben cumplir la licencia del modelo original.
- No apto para tareas de texto, razonamiento, codigo ni agentes: es exclusivamente un adaptador de generacion de imagen.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnWoj/flux3-klein-identity-v1
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Licencia FLUX Kommunity: https://huggingface.co/black-forest-labs/flux-3-image-klein-base/blob/main/LICENSE.md
