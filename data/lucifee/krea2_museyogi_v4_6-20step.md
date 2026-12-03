# Lucifee/Krea2_MuseYogi_V4_6-20step

## Resumen

Krea2 MuseYogi V4 6-20step es una cuantizacion GGUF del modelo de difusion text-to-image Krea2 MuseYogi V4, publicada por el usuario Lucifee. El repositorio no contiene un modelo entrenado desde cero, sino una version comprimida y calibrada del modelo original, empaquetada especificamente para inferencia en dispositivos moviles con 16 GB de RAM o mas. La cuantizacion emplea una matriz de importancia (iMatrix) para decidir que capas mantienen precision Q8 y cuales se comprimen a Q4.

El modelo resuelve el problema de ejecutar generacion de imagenes fotorrealistas en hardware de movil, un escenario donde el modelo original en precision completa no cabe. Segun la model card, la combinacion de Q8 en capas sensibles y Q4 en capas generales busca preservar poros de la piel, dispersion subsuperficial y estructura facial, evitando artefactos tipicos de las cuantizaciones agresivas.

El pipeline declarado es text-to-image y la licencia es openrail. El repositorio tiene 7,7 GB y acumula 140 descargas. No se dispone de informacion sobre el numero de parametros del modelo base, el contexto (no aplica a difusion), los idiomas de los prompts ni los datos de entrenamiento originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT, segun la model card) |
| Parametros totales | 12.820.073.036 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | GGUF hibrida Q8/Q4 calibrada con iMatrix |
| Idiomas soportados | no disponible |
| Licencia | openrail |
| Formato de pesos | GGUF (un unico archivo hibrido Q8/Q4) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un DiT (Diffusion Transformer) y lo vincula a la familia Krea 2 Turbo. No se detalla el numero de bloques, la dimension de las capas ni el esquema de atencion. El repositorio no incluye informacion sobre el dataset de entrenamiento original, el numero de pasos de difusion usados en el preentrenamiento ni si hubo ajuste fino con preferencias humanas.

La innovacion tecnica del repositorio es la cuantizacion con matriz de importancia: durante la calibracion se mide la importancia de las activaciones de cada capa y se asignan precisiones Q8 a las capas sensibles y Q4 a las generales. El autor afirma que esto reduce la degradacion a bajos bits y evita el efecto de piel plastica. El archivo resultante esta pensado para cargarse en runtimes GGUF compatibles con DiT en movil, como Nightmare. Los ajustes recomendados son el muestreador er_sde (o los planificadores simple y beta), entre 6 y 20 pasos (8-12 recomendados en movil) y CFG 1.0.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de prompts de texto.
- Enfasis declarado en retrato realista: poros de la piel, dispersion subsuperficial y estructura facial de rasgos de Asia Oriental.
- Ejecucion en dispositivos moviles con 16 GB o mas de RAM mediante el runtime Nightmare.
- Rango de pasos configurable de 6 a 20, con equilibrio velocidad/calidad recomendado en 8-12 pasos.
- Compatibilidad con muestreadores er_sde, simple y beta.
- No se documentan capacidades de edicion de imagen, inpainting, control por imagen, tool calling ni agentes.

## Casos de uso

- Generacion de retratos en movil: el modelo esta cuantizado para cargarse en un telefono de 16 GB de RAM y producir retratos fotorrealistas en 8-12 pasos, lo que permite flujos de creacion de avatares sin conexion a un servidor.
- Prototipado rapido de personajes: con CFG 1.0 y pocos pasos, un desarrollador puede iterar prompts de personajes fotorrealistas en local antes de pasar a un modelo mayor en la nube.
- Aplicaciones de demostracion on-device: util para apps que necesitan generar imagenes sin enviar prompts a un servicio externo, reduciendo latencia y coste de API.
- Generacion de material grafico para juegos o narrativa interactiva en dispositivos de gama alta, donde el realismo de piel y ojos es relevante.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia practica de calibracion iMatrix con mezcla Q8/Q4 para investigadores que estudian la degradacion de modelos de difusion a bajos bits.
- Pruebas de integracion con runtimes GGUF moviles: util para validar cargadores DiT compatibles con GGUF en Android o iOS antes de desplegar un pipeline de generacion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: la model card indica 16 GB o mas para ejecucion movil; el repositorio ocupa 7,7 GB, por lo que se necesita espacio libre equivalente mas margen para el runtime.
- GPU recomendadas: no disponible. El modelo esta orientado a inferencia movil, no a GPU de escritorio.
- Cabe en GPU consumer: no confirmado. El tamano del archivo (7,7 GB) sugiere que podria cargarse en GPUs con 8-12 GB de VRAM, pero no hay documentacion al respecto.
- Despliegue: runtime Nightmare u otros cargadores DiT compatibles con GGUF en movil.
- Latencia y throughput: no disponibles; dependen del dispositivo y del numero de pasos (8-12 recomendados).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de retrato fotorrealista con enfasis en rasgos de Asia Oriental, puede reproducir sesgos de representacion del dataset original.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o de iluminacion incoherentes, especialmente por debajo de 8 pasos.
- La cuantizacion Q4 puede degradar detalles finos en prompts complejos; el autor solo garantiza la preservacion de piel, ojos y pelo.
- No hay informacion sobre idiomas de los prompts; se desconoce si el encoder de texto subyacente soporta castellano con calidad.
- Licencia openrail: permite uso comercial con condiciones, pero conviene revisar las restricciones de la licencia original del modelo base Krea2 MuseYogi V4, ya que la cuantizacion hereda sus terminos.
- El repositorio tiene muy poca traccion (140 descargas, 0 likes) y no hay validacion independiente de la calidad de la cuantizacion.
- El runtime Nightmare es el unico mencionado; la compatibilidad con otras herramientas no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucifee/Krea2_MuseYogi_V4_6-20step
- Modelo base y creditos: Stable Yogi / Krea 2 (sin enlace directo en la informacion disponible)
