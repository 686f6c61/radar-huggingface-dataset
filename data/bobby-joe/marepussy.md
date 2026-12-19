# Bobby-Joe/MarePussy

## Resumen

MarePussy es un LoRA (Low-Rank Adaptation) experimental desarrollado por el usuario Bobby-Joe sobre el modelo base circlestone-labs/Anima. Se trata de un adaptador de bajo rango orientado a la generacion de imagenes de contenido sexual explicito de anatomia genital equina femenina realista. El repositorio ocupa 1,0 GB y se distribuye con la etiqueta `not-for-all-audiences`, lo que restringe su acceso a contenido para adultos.

El adaptador no es un modelo independiente: requiere cargarse sobre el checkpoint base Anima para funcionar. Su autoria corresponde a Bobby-Joe y su publicacion en Hugging Face acumula 0 descargas y 2 likes, lo que indica un proyecto de nicho con difusion muy limitada. La model card documenta multiples versiones iterativas (0.22, 0.34, 0.40, 0.49 y 0.53) con cambios en proporciones, angulos, iluminacion y etiquetado de estados anatomicos.

La relevancia de esta ficha es limitada desde el punto de vista tecnico general, pero resulta representativa de un caso de uso especializado de LoRA sobre modelos de difusion: adaptacion de dominio mediante etiquetas personalizadas y control fino de atributos visuales. No se dispone de informacion sobre arquitectura interna del modelo base, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Anima |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 1,0 GB; el formato concreto de los ficheros no se indica) |

Datos adicionales del repositorio: dimension y alpha del LoRA incrementados a 32/16 en la version 0.40; modelo base `circlestone-labs/Anima`; relacion `adapter`.

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de adaptacion de bajo rango que se inyectan en las capas del modelo base Anima durante la inferencia. La model card indica que en la version 0.40 se aumento la dimension y el alpha del adaptador a 32/16 para mejorar la generacion de estados intermedios. No se especifica sobre que capas del modelo base se aplica el adaptador ni el rango exacto de las matrices.

El entrenamiento se realizo mediante iteraciones sucesivas documentadas en la model card: versiones 0.22, 0.34, 0.40, 0.49 y 0.53. La version 0.53 corresponde al epoch 106 y se marca como experimental. Se introdujeron etiquetas personalizadas para estados anatomicos (`<l:pursed>`, `<l:peeking>`, `<l:emerging-clit>`, `<l:emerged-clit>`, `<l:exposed-clit>`, `<l:wide-open>`) y para tono de piel (`<v:dark>`, `<v:light>`). No se dispone de informacion sobre el numero de imagenes del dataset, la composicion del mismo, ni si se aplicaron tecnicas de regularizacion o fine-tuning adicionales.

## Capacidades

- Generacion de imagenes de anatomia genital equina femenina realista sobre el modelo base Anima.
- Control de estados anatomicos mediante etiquetas personalizadas de la familia `<l:...>`.
- Control de tono de piel mediante etiquetas `<v:dark>` y `<v:light>`.
- Soporte de prompts con etiquetas de tipo de plano (macro, close-up) y de color (dark skin, pale anus, pale labia).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de imagenes para proyectos de arte digital adulto: el LoRA permite controlar estados anatomicos concretos mediante etiquetas, lo que facilita la produccion consistente de ilustraciones dentro de un flujo de trabajo con el checkpoint Anima.
- Experimentacion con tecnicas de LoRA y etiquetado personalizado: el repositorio documenta de forma detallada la evolucion entre versiones y el efecto de etiquetas como `<l:pursed>` o `<v:dark>`, lo que lo convierte en un caso de estudio sobre control fino de atributos en adaptadores de bajo rango.
- Investigacion sobre sesgos y contenido explicito en modelos de difusion: al estar marcado como `not-for-all-audiences` y documentar problemas conocidos (por ejemplo, la inversion de la labia en vistas frontales), puede servir como material de analisis de fallos y artefactos en generacion de contenido sensible.
- Pruebas de robustez de prompts: la model card describe comportamientos dependientes del checkpoint y de la resolucion, utiles para evaluar la sensibilidad de LoRA a cambios de prompt y de modelo base.
- Evaluacion de artefactos de generacion: la documentacion menciona artefactos en la base de la labia y su mitigacion mediante prompts negativos (`fluids on labia`) o aumento de resolucion, lo que permite estudiar estrategias de mitigacion.
- Uso educativo sobre adaptadores de difusion: la estructura de versiones y las notas de prompting ofrecen un ejemplo practico de como se documenta y versiona un LoRA en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un LoRA sobre Anima, los requisitos dependen del checkpoint base, que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros entornos. Al tratarse de un adaptador de difusion, el despliegue tipico seria mediante un entorno de generacion de imagen compatible con LoRA, pero no se especifica en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRA de contenido explicito sobre modelos de difusion) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Contenido explicito para adultos: el repositorio esta etiquetado como `not-for-all-audiences` y genera imagenes sexuales explicitas; no es apto para entornos generalistas ni para usuarios no adultos.
- Licencia no disponible: no se indica la licencia del adaptador, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor antes de cualquier despliegue.
- Problema conocido de vista frontal: la model card advierte de que, cuando la parte frontal o inferior del personaje es visible, la labia aparece invertida, y senala que con el dataset actual probablemente no se corrija.
- Dependencia del checkpoint base: el comportamiento del LoRA varia segun el checkpoint de Anima utilizado; el tamano del clitoris y la calidad de los detalles dependen del modelo base.
- Artefactos de generacion: pueden aparecer artefactos en la base de la labia, especialmente en planos alejados y en estado pursed; se sugiere usar prompts negativos o aumentar la resolucion.
- Estados anatomicos poco fiables: la model card indica que existen otros estados ademas de `<l:pursed>` y `<l:exposed-clit>` pero que no son fiables.
- Cobertura desigual de tonos de piel: el tono oscuro esta mejor representado en los datos de entrenamiento que el tono palido, cuyo estado expuesto es una aproximacion del version oscura.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones formales; al ser un modelo de difusion, el riesgo se manifiesta como artefactos visuales y desviaciones anatomicas, no como alucinacion textual.
- Idiomas: no se especifican; los ejemplos de prompting estan en ingles y no hay evidencia de soporte para otros idiomas.
- Version experimental: la version 0.53 (epoch 106) se marca como experimental y el autor no indica haberla probado en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bobby-Joe/MarePussy
- Modelo base: https://huggingface.co/circlestone-labs/Anima
