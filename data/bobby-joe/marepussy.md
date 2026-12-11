# Bobby-Joe/MarePussy

## Resumen
MarePussy es un adaptador LoRA desarrollado por el usuario Bobby-Joe para el modelo de difusion Anima (circlestone-labs/Anima). No se trata de un modelo de lenguaje ni de un transformer generativo de texto, sino de un ajuste fino de bajo rango (LoRA) orientado a la generacion de imagenes, concretamente a la representacion de genitales femeninos equinos en contextos de arte digital para adultos. El repositorio ocupa 0,8 GB y se distribuye unicamente como pesos de adaptador, no como modelo completo.

El proyecto se encuentra en desarrollo iterativo, con versiones documentadas que van de la 0.22 a la 0.53 (epoch 106, marcada como experimental). Cada version introduce mejoras en proporciones, angulos, iluminacion y detalle de texturas, ademas de un sistema de etiquetas propias para controlar estados anatomicos y tonos de piel. La version 0.40 aumento las dimensiones del adaptador a dim/alpha de 32/16.

Por su naturaleza, la relevancia es muy acotada: interesa a creadores de contenido grafico para adultos que trabajen con el checkpoint Anima y necesiten un control fino sobre esta clase de imagenes. No aporta capacidades de razonamiento, codigo ni comprension del lenguaje, y su licencia no esta declarada, lo que impide evaluar su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Anima |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompting se documenta en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,8 GB, presumiblemente safetensors) |

## Arquitectura y entrenamiento
El adaptador se construye sobre circlestone-labs/Anima, un modelo de difusion de imagenes, mediante la tecnica LoRA: se congelan los pesos del modelo base y se entrenan matrices de bajo rango que modifican el comportamiento de las capas de atencion y proyeccion. En la version 0.40 el autor indica haber aumentado dim/alpha a 32/16, lo que incrementa el tamano del fichero y la capacidad de captura de detalle. No se especifican el numero de pasos de entrenamiento, el volumen del dataset ni la composicion exacta de las imagenes utilizadas.

El entrenamiento es puramente visual y supervisado por pares imagen-etiqueta. El autor documenta un etiquetado manual con etiquetas propias para estados anatomicos (`<l:pursed>`, `<l:peeking>`, `<l:emerging-clit>`, `<l:emerged-clit>`, `<l:exposed-clit>`, `<l:wide-open>`) y para el tono de piel (`<v:dark>`, `<v:light>`). No hay indicios de RLHF, DPO ni tecnicas de alineacion; tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades
- Generacion de imagenes de arte digital para adultos centradas en anatomia equina femenina, sobre el checkpoint Anima.
- Control granular del estado labial mediante etiquetas propias encadenables, con incremento gradual de visibilidad del clitoris hasta `<l:emerged-clit>`.
- Diferenciacion de tonos de piel claros y oscuros mediante `<v:light>` y `<v:dark>`, con mejor representacion del tono oscuro en los datos de entrenamiento.
- Soporte de planos macro y primeros planos extremos con texturas detalladas, segun la version 0.34.
- Compatibilidad con poses de sentado y tumbado lateral, que deforman la anatomia de forma mas realista.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por no ser un modelo de lenguaje.
- No dispone de modo thinking, vision por comprension ni audio.

## Casos de uso
- Ilustracion de personajes antropomorficos para ficcion adulta: el LoRA se aplica sobre Anima para generar escenas consistentes con la anatomia descrita, usando las etiquetas de estado para ajustar el grado de detalle.
- Creacion de hojas de referencia de personaje: combinando `<v:dark>` o `<v:light>` con las etiquetas de estado se pueden producir variantes controladas de un mismo personaje para mantener coherencia visual entre ilustraciones.
- Render de primeros planos macro: la version 0.34 documenta mejoras especificas en texturas para macro y close-up extremo, utiles para encargos de detalle anatomico.
- Pruebas de composicion y angulos: las versiones posteriores reducen el impacto del LoRA en la composicion, permitiendo generar angulos altos, bajos y tres cuartos sin que el adaptador fuerce un encuadre cerrado.
- Iteracion de prompts en flujos de trabajo con Stable Diffusion: el adaptador se integra en pipelines habituales de generacion por difusion, cargandolo junto al checkpoint base y ajustando pesos del LoRA.
- Exploracion artistica de estados intermedios: la secuencia de etiquetas labiales permite generar variaciones graduales para estudios de forma o animaciones cuadro a cuadro.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de difusion orientado a un dominio muy especifico, no existen metricas estandar (MMLU, HumanEval, GSM8K) aplicables.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint Anima y de la resolucion de imagen, no solo del adaptador de 0,8 GB.
- El adaptador en si ocupa 0,8 GB en disco y se carga en memoria junto al modelo base, por lo que el requisito dominante es el del checkpoint Anima.
- GPU recomendadas: no disponible. Al no documentarse el tamano del modelo base, no se puede confirmar si cabe en GPU de consumo como RTX 3060, 4070 o 4090.
- Opciones de despliegue: no documentadas. Por el formato LoRA, es esperable su uso en interfaces de difusion como Automatic1111, ComfyUI o Diffusers, pero el autor no lo especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye otros LoRA comparables ni datos de rendimiento que permitan una comparacion objetiva con alternativas de la misma categoria.

## Limitaciones y advertencias
- Contenido para adultos: el modelo esta disenado explicitamente para generar material sexual explicito, lo que restringe su uso a contextos legales y platforms que lo permitan.
- Licencia no declarada: al no especificarse, no se puede asumir permiso para uso comercial ni para redistribucion; conviene contactar con el autor antes de integrarlo en productos.
- Problema conocido de vista frontal: cuando se muestra la parte frontal o inferior del personaje, los labios aparecen invertidos; el autor indica que probablemente no se corrija con el dataset actual.
- Artefactos en la base de los labios: el autor recomienda anadir "fluids on labia" al prompt negativo o aumentar la resolucion para mitigarlos.
- Dependencia del checkpoint: el resultado varia segun la version de Anima utilizada; el tamano del clitoris y el realismo de ciertos estados dependen del checkpoint.
- Etiquetas inestables: el autor senala que varias etiquetas de estado distintas de las documentadas son poco fiables.
- Representacion desigual: el tono de piel oscuro esta mejor representado que el claro, cuyo estado expuesto es solo una aproximacion.
- Riesgo de alucinacion anatomica: al ser un modelo generativo, puede producir deformaciones o combinaciones no realistas, especialmente en cuerpos completos.
- Sin soporte linguistico ni de texto: no debe evaluarse como modelo de lenguaje ni usarse para tareas de NLP.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Bobby-Joe/MarePussy
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
