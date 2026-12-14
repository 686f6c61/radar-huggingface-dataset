# 9dooooo/LightPollutionRemoval

## Resumen

LightPollutionRemoval es un adaptador LoRA de rango 512, junto con dos componentes convolucionales auxiliares, disenado para eliminar la contaminacion luminica en fotografias nocturnas de paisajes urbanos. Lo desarrolla el autor 9dooooo (Wang, Hao y colaboradores segun la citacion del paper) y se apoya en el modelo base FLUX.1-Kontext-dev de Black Forest Labs, del que se ha eliminado la rama de texto para operar como un backbone puramente de imagen con flow matching.

El problema que resuelve es concreto: en fotografias nocturnas urbanas, la luz artificial se dispersa en la atmosfera y genera halos locales y un resplandor difuso de cielo (sky glow) que degrada el contraste, el color y la estructura de fondo. El modelo separa estimaciones de fuentes de luz y de resplandor disperso mediante una red convolucional Field Predictor y un Pollution-Aware Updater de 57 capas, suprimiendo la contaminacion sin borrar fuentes de luz reales.

Es relevante para fotografia computacional, astrofotografia urbana y pipelines de restauracion de imagen. Se publica con licencia MIT para los pesos del adaptador, aunque el modelo base FLUX.1-Kontext-dev arrastra su propia licencia no comercial, lo que condiciona el uso en produccion. El repositorio ocupa 2.5 GB y acumula 130 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer FLUX.1-Kontext (flow matching, solo rama de imagen) + Field Predictor convolucional + Pollution-Aware Updater de 57 capas |
| Parametros totales | No disponible (LoRA de rango 512; el backbone FLUX.1-Kontext no se redistribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 4-bit (flag `--quantize-4bit` en el script de inferencia); otras no documentadas |
| Idiomas soportados | No disponible (modelo de imagen sin rama de texto) |
| Licencia | MIT para pesos e inferencia; modelo base bajo FLUX.1-dev Non-Commercial License |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, `pollution_net.safetensors`, `pollution_processor.safetensors`) |

## Arquitectura y entrenamiento

El sistema combina tres piezas. La primera es un LoRA de rango 512 (2.23 GiB) aplicado sobre el transformer de FLUX.1-Kontext, al que se ha retirado la rama de texto no utilizada, de modo que el backbone opera unicamente con condicionamiento de imagen mediante flow matching. La segunda es `pollution_net`, un predictor de campo convolucional de 380 KiB que estima por separado las fuentes de luz y el campo de contaminacion (resplandor disperso). La tercera es `pollution_processor`, un actualizador de 57 capas (93.5 MiB) que emplea esas dos estimaciones para suprimir halos locales y sky glow preservando fuentes de luz genuinas, equilibrio de color y estructuras de fondo limpias.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de restauracion de imagen, el entrenamiento seria supervisado sobre pares de imagenes contaminadas y limpias, pero este extremo no se detalla en la informacion disponible. La innovacion tecnica destacable es el desacoplamiento explicito entre fuentes de luz y resplandor disperso, que permite controlar la supresion de halos sin eliminar puntos de luz reales.

## Capacidades

- Restauracion de imagenes nocturnas: eliminacion de contaminacion luminica con preservacion de fuentes de luz reales.
- Supresion de halos locales alrededor de farolas y luminarias.
- Reduccion del resplandor difuso de cielo (sky glow) en paisajes urbanos nocturnos.
- Preservacion del equilibrio de color y de las estructuras de fondo tras la restauracion.
- Generacion image-to-image mediante flow matching sobre el backbone FLUX.1-Kontext.
- Inferencia por lotes sobre directorios de imagenes (segun el repositorio de codigo).
- Visualizacion de los campos estimados de fuente de luz y contaminacion.
- Fusion local opcional del LoRA en el modelo base.
- No soporta texto, tool calling, agentes ni capacidades multilingues: la rama de texto ha sido eliminada.

## Casos de uso

- Restauracion de fotografia nocturna urbana: el modelo procesa una imagen contaminada y devuelve una version con el cielo mas limpio y los halos atenuados, adecuado para fotografia de calle y paisaje urbano.
- Astrofotografia desde entornos urbanos: permite recuperar senal de cielo en capturas realizadas cerca de nucleos de luz artificial, donde el sky glow domina la exposicion.
- Postprocesado en flujos de revelado RAW: se integra como paso image-to-image tras la conversion inicial, antes del ajuste tonal final.
- Archivo y patrimonio fotografico: recuperacion de fotografias nocturnas historicas degradadas por iluminacion urbana intensa.
- Pipelines de vision por computador: preprocesado de imagenes nocturnas para tareas posteriores de deteccion o segmentacion que se ven afectadas por halos y bajo contraste.
- Investigacion en restauracion de imagen: base reproducible (paper, codigo y pesos) para comparar tecnicas de separacion de fuentes de luz y dispersion atmosferica.
- Procesado por lotes de catalogos fotograficos: el repositorio ofrece inferencia sobre directorios completos, util para normalizar colecciones de imagenes nocturnas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el LoRA pesa 2.23 GiB y los componentes auxiliares suman unos 94 MiB, pero la inferencia requiere cargar el backbone FLUX.1-Kontext completo (no redistribuido en este repositorio).
- El flag `--quantize-4bit` reduce los requisitos de memoria del backbone, lo que hace viable la ejecucion en GPU de consumo, aunque no se especifica el umbral exacto de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del backbone FLUX, se presume necesario al menos una GPU de gama alta, pero no se confirma.
- Opciones de despliegue: script `infer.py` del repositorio oficial con soporte de cuantizacion 4-bit; integracion con la libreria diffusers; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de eliminacion de contaminacion luminica ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo base FLUX.1-Kontext-dev esta bajo la FLUX.1-dev Non-Commercial License, por lo que el uso comercial del conjunto queda restringido pese a que los pesos del adaptador sean MIT.
- Es un modelo exclusivamente de imagen: no procesa texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan sesgos especificos, pero al entrenar sobre fotografias de paisajes urbanos nocturnos puede generalizar peor en otros tipos de escena (interiores, retratos, paisajes sin luz artificial).
- Riesgo de artefactos o eliminacion excesiva de luz en fuentes tenues o de pequeno tamano si la separacion fuente/resplandor falla.
- No hay datos publicados de benchmarks que permitan estimar la fidelidad de la restauracion ni compararla con alternativas.
- El repositorio tiene un volumen de descargas bajo (130) y cero likes, lo que sugiere validacion comunitaria limitada.
- El paper referenciado (arXiv:2604.09145) debe consultarse para conocer detalles de evaluacion y limitaciones declaradas por los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/9dooooo/LightPollutionRemoval
- Paper: https://arxiv.org/abs/2604.09145
- Codigo: https://github.com/SenVy-WH/LightPollutionRemoval
- Pagina del proyecto: https://senvy-wh.github.io/LightPollutionRemoval/
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/blob/main/LICENSE.md
