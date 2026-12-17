# Bobby-Joe/MarePussy_MOSS

## Resumen

MarePussy_MOSS es un adaptador LoRA de tipo imagen publicado por el usuario Bobby-Joe sobre el modelo base OpenMOSS-Team/MOSS-Image-Base. Su proposito declarado es la generacion de imagenes fotorrealistas de genitales equinos femeninos, con control fino sobre estados anatomicos y colores mediante etiquetas especiales. El repositorio ocupa 1,0 GB y contiene unicamente pesos de adaptador, no un modelo completo.

Se trata de un adaptador de la categoria de modelos de difusion para generacion de imagenes, etiquetado por el autor como "not-for-all-audiences" por su contenido explicito. El autor distribuye varias versiones experimentales (0.49, 0.51, 0.53, 0.58 y 0.59) con diferencias en estilizacion, realismo y sangrado de color, y documenta en la model card los parametros de muestreo recomendados (euler + simple, skip 22) y los prompts de ejemplo.

La relevancia tecnica del artefacto es limitada fuera de su nicho: no aporta innovaciones de arquitectura propias, sino un ajuste fino de bajo rango sobre un modelo de difusion existente. No se dispone de informacion sobre licencia, idiomas, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusion de imagenes (base: OpenMOSS-Team/MOSS-Image-Base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (pesos de adaptador; se usa con el modelo base en su formato original) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 1,0 GB con adaptador LoRA; el autor menciona dimension de rango 32 en las versiones 0.53 y 0.58) |

## Arquitectura y entrenamiento

El artefacto es un LoRA (Low-Rank Adaptation) aplicado sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion para generacion de imagenes. No se documenta la arquitectura interna del modelo base en la informacion disponible, ni el numero de parametros del adaptador. El autor indica que las versiones 0.53 y 0.58 usan dimension de rango 32 y generan archivos de mayor tamano que el resto.

El entrenamiento se realizo sobre un dataset propio de imagenes de genitales equinos femeninos, con etiquetado especifico para estados anatomicos y colores. Las versiones se distinguen por epoca: 0.49 (epoca 56), 0.51 (epoca 54), 0.53 (epoca 56), 0.58 (epoca 60) y 0.59 (epoca 60). No se informa del numero de imagenes, resolucion de entrenamiento, funcion de perdida, ni de si hubo tecnicas de regularizacion o ajuste adicional. Tampoco se documenta el proceso de cuantizacion ni el formato exacto de los pesos del adaptador.

## Capacidades

- Generacion de imagenes fotorrealistas de genitales equinos femeninos, con control de estado anatomico mediante etiquetas (por ejemplo, `<l:pursed>`, `<l:peeking>`, `<l:exposed-clit>`, `<l:wide-open>`).
- Control de color de genitales mediante etiquetas (`<v:dark>`, `<v:light>`, `<v:two-tone>`) y de color de pelaje mediante prefijos de texto (por ejemplo, "bay fur", "pinto fur").
- Composicion de planos: macro (relacion de aspecto 1:1 o 2:3), close-up (9:16) y vistas de tres cuartos o desde abajo.
- Aceptacion variable de estilizacion segun la version: la 0.53 es la mas permisiva con estilos, mientras que las versiones 0.5x tienen menos influencia sobre el estilo que las anteriores.
- Compatibilidad con LoRAs de estilo adicionales para resultados estilizados (el autor recomienda combinarlos con pesos de 1,5 a 2,0).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision por computador, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion de imagenes de referencia anatomica equina: el adaptador permite producir planos controlados de genitales de yegua con estado y color especificados mediante etiquetas, util como material de referencia visual.
- Ilustracion de contenido explicito de tematica equina: el modelo esta disenado especificamente para este nicho y ofrece control de composicion (macro, close-up, vistas) que un modelo base generico no proporciona.
- Experimentacion con LoRAs de bajo rango sobre modelos de difusion: el repositorio sirve como ejemplo practico de adaptacion de un modelo base con etiquetas personalizadas y multiples versiones por epoca.
- Investigacion sobre sesgos y control de contenido en modelos de difusion: el artefacto ilustra como un LoRA puede especializar un modelo base hacia un dominio concreto y explicito, lo que resulta relevante para estudios de seguridad y moderacion.
- Pruebas de combinacion de LoRAs: el autor documenta la interaccion con LoRAs de estilo y con LoRAs turbo, lo que permite evaluar el comportamiento de composicion de adaptadores.
- Evaluacion de tecnicas de prompting con etiquetas especiales: el uso de etiquetas `<l:...>` y `<v:...>` y de descripciones en lenguaje natural para estados intermedios sirve para estudiar el control fino en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MOSS-Image-Base, cuyos requisitos no se detallan en la informacion proporcionada. El repositorio del adaptador ocupa 1,0 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican en la informacion disponible. El autor menciona el uso con los modelos MOSS-Image Base, MOSS-Image SFT y Juggernaut v1 (no turbo).
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo recomendados por el autor: scheduler euler con sampler simple y skip 22; alternativa er_sde con sgm_uniform y skip 22 o 22,26 para realismo.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRAs especializados en contenido explicito equino sobre modelos de difusion).

## Limitaciones y advertencias

- Contenido explicito: el modelo esta etiquetado como "not-for-all-audiences" y genera imagenes de contenido sexual explicito con animales. Su uso puede estar restringido o prohibido segun la legislacion aplicable en cada jurisdiccion.
- Licencia no disponible: no se especifica la licencia del adaptador ni las restricciones de uso comercial o redistribution, lo que impide determinar si su uso en produccion es legalmente viable.
- Limitacion anatomica conocida: el autor advierte que la vulva aparece invertida cuando el personaje se ve desde el frente o desde abajo en lugar de desde atras.
- Sangrado de color: las versiones 0.53 y 0.58 presentan sangrado de color en labios claros, pudiendo generar labios y clitoris oscuros de forma no deseada.
- Etiquetas poco fiables: algunas etiquetas de estado anatomico son inconsistentes y el autor recomienda usar lenguaje natural para estados intermedios.
- Dependencia del modelo base: el adaptador requiere MOSS-Image-Base o variantes compatibles; no funciona de forma autonoma.
- Sesgos de datos: el color gris oscuro esta mejor representado en el entrenamiento que el rosa palido, que no siempre se consigue.
- Riesgo de alucinacion visual: no se documenta, pero al ser un modelo de difusion puede generar anatomias incoherentes en composiciones no vistas durante el entrenamiento.
- Idiomas: los ejemplos de prompt estan en ingles; no se documenta soporte para otros idiomas.
- Repositorio con 0 descargas y 3 likes: el artefacto tiene muy poca validacion comunitaria y el propio autor indica que las versiones son experimentales y no estan suficientemente probadas.

## Enlaces

- Hugging Face: https://huggingface.co/Bobby-Joe/MarePussy_MOSS
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
