# eschatialabs/Deixis-0.8B

## Resumen

Deixis-0.8B es un modelo de vision-lenguaje de pequeno tamano especializado en "screen grounding": recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve una accion concreta sobre la interfaz (un clic, una caja delimitadora, un arrastre o una negativa explicita cuando el objetivo no esta en pantalla). Lo desarrolla Eschatia Labs (Mert Kaya, con Berk Demirci de TED University) y se presenta como la variante pequena de la familia Deixis, pensada para ejecutarse en el dispositivo del usuario o en maquinas aisladas con memoria ajustada; segun la model card, esta version de 0,8B esta disenada para correr en el navegador.

El modelo parte de Hcompany/Holo-3.1-0.8B y se afina sobre la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`). Cuenta con 852.985.920 parametros en safetensors y pesos en bfloat16. Su propuesta diferencial no es solo acertar el punto de clic, sino estructurar la respuesta en cuatro formas JSON sobre una rejilla normalizada de 0 a 1000 y, sobre todo, saber negarse cuando el elemento solicitado no existe, un comportamiento critico para agentes de computer-use que operan sobre interfaces reales.

Es relevante ahora porque el grounding de interfaz es el cuello de botella de los agentes que controlan ordenadores, y la mayoria de modelos capaces son grandes y costosos. Deixis-0.8B demuestra que un modelo por debajo de los mil millones de parametros puede mejorar sustancialmente a su base en clic, caja, arrastre y rechazo, con licencia Apache-2.0 tanto en pesos como en receta de entrenamiento y benchmark bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con atencion lineal |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se detallan otras cuantizaciones oficiales |
| Idiomas soportados | ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Deixis-0.8B es un modelo vision-lenguaje construido sobre la arquitectura Qwen3.5, que incorpora kernels de atencion lineal (dependencia `flash-linear-attention`). Se obtiene por ajuste fino supervisado del modelo Hcompany/Holo-3.1-0.8B. La salida esta fuertemente estructurada: cada respuesta es un unico objeto JSON sobre una rejilla de 0 a 1000 relativa a la captura, con cuatro formas posibles (clic con `x`/`y`, caja con `box`, arrastre con `start`/`end` y negativa con `not_found`). Para obtener pixeles se multiplica la coordenada x por el ancho dividido entre 1000 y la y por la altura dividida entre 1000.

Los datos de entrenamiento proceden de pantallas en ingles, turco y aleman exclusivamente; las mejoras observadas en japones, coreano y chino se atribuyen a transferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor publica ademas la receta de entrenamiento y el benchmark DeixisBench, y menciona la posibilidad de cargar una mezcla de pesos mediante `revision="alpha-0.5"`. Los pesos fusionados se guardaron con `transformers` 5.26.0.

## Capacidades

- Grounding de interfaz en cuatro formas: clic puntual, caja delimitadora, arrastre entre dos puntos y negativa explicita.
- Salida JSON normalizada sobre rejilla 0-1000, facil de parsear e integrar en pipelines de agentes.
- Deteccion de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento no esta en pantalla.
- Multilingue en seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado.
- Comprension de capturas de pantalla de aplicaciones de escritorio y editores de codigo, segun los ejemplos de la model card.
- Capacidad conversacional de tipo vision-lenguaje heredada de la arquitectura base.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Agentes de computer-use en escritorio: el modelo traduce instrucciones como "pulsa Guardar" en coordenadas de clic sobre la captura, lo que permite automatizar flujos de RPA sobre aplicaciones sin API.
- Automatizacion de pruebas de interfaz: dado un mockup o una captura de la aplicacion, el modelo localiza botones y campos para generar acciones de test end-to-end, con la ventaja de que la negativa ante elementos ausentes evita falsos positivos en aserciones.
- Asistentes de accesibilidad: un usuario describe verbalmente lo que quiere hacer y el modelo devuelve el punto o la caja del control correspondiente, con soporte en seis idiomas para usuarios no angloparlantes.
- Ejecucion en navegador o en dispositivo: al ser un modelo de 0,8B y segun la model card disenado para correr en el navegador, encaja en extensiones o aplicaciones locales que no pueden enviar capturas a la nube por privacidad.
- Entornos aislados o air-gapped: su tamano reducido y licencia Apache-2.0 permiten desplegarlo en maquinas con memoria ajustada y sin conexion, por ejemplo en estaciones de trabajo de sectores regulados.
- Anotacion y curacion de datasets de interfaz: el modelo puede preetiquetar clics, cajas y arrastres sobre capturas masivas, y su tasa de rechazo permite filtrar muestras donde el objetivo no aparece.
- Enrutamiento de tareas de arrastre: instrucciones como mover un archivo a una carpeta se resuelven con la forma `start`/`end`, util para automatizar gestores de archivos o tableros kanban.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (DeixisBench test v2, sin verificacion externa):

| Metrica | Deixis-0.8B | Base Holo-3.1-0.8B |
|---|---|---|
| Click accuracy (refusal prompt) | 44,5 % | 30,6 % |
| Box IoU50 | 29,8 % | 1,3 % |
| Drag accuracy | 31,7 % | 9,0 % |
| Absent targets refused | 63,3 % | 20,8 % |
| Present targets refused (menor es mejor) | 5,5 % | 24,9 % |

La model card indica que la precision de clic mejora en los seis idiomas, con incrementos de entre 9,0 puntos (chino) y 21,2 puntos (turco). No se publican en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con pesos en bfloat16 y 0,85B parametros, el modelo ocupa del orden de 1,7 GB solo en pesos; sumando el procesador visual y el contexto, cabe holgadamente en GPUs de 8 GB o menos.
- GPUs recomendadas: los runs de evaluacion del autor usaron L4 y A100. Los kernels de atencion lineal de Qwen3.5 requieren una GPU mas moderna que la T4.
- GPU de consumo: si, cabe en tarjetas consumer modernas (por ejemplo, RTX 3060 en adelante); la model card apunta a ejecucion en el navegador para esta variante.
- Despliegue: soportado con `transformers` 5.26.0 y `flash-linear-attention` 0.6.1, o mediante `vllm>=0.34`. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card compara principalmente la variante Deixis-4B con modelos externos; para la version 0,8B la referencia directa es su modelo base. Datos disponibles:

| Modelo | Parametros | Contexto | Box IoU50 | Drag accuracy | Rechazo de ausentes | Falsos rechazos | Licencia |
|---|---|---|---|---|---|---|---|
| Deixis-0.8B | 0,85B | no disponible | 29,8 % | 31,7 % | 63,3 % | 5,5 % | Apache-2.0 |
| Holo-3.1-0.8B (base) | 0,8B (aprox.) | no disponible | 1,3 % | 9,0 % | 20,8 % | 24,9 % | no disponible |
| Deixis-4B (hermano mayor) | 4B (aprox.) | no disponible | 46,2 % | 37,0 % | 70,6 % | 4,3 % | Apache-2.0 |
| Qwen3-VL-4B | 4B (aprox.) | no disponible | no disponible | no disponible | 73,9 % | 34,2 % | no disponible |

Segun la model card, dos modelos UI-Venus-1.5 superan a la familia Deixis en precision de clic. No hay datos comparativos especificos de la variante 0,8B frente a otros modelos pequenos de grounding.

## Limitaciones y advertencias

- El entrenamiento uso pantallas en ingles, turco y aleman; el rendimiento en japones, coreano y chino depende de transferencia y no de datos directos.
- La precision de clic del 44,5 % y el IoU50 del 29,8 % implican que una fraccion importante de las acciones es incorrecta; no es apto para automatizacion sin verificacion en tareas criticas.
- Tasa de falsos rechazos del 5,5 %: el modelo puede negarse a actuar sobre elementos que si estan presentes.
- Riesgo de alucinacion de coordenadas: al devolver siempre JSON estructurado, puede producir puntos plausibles pero erroneos cuando no reconoce el objetivo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros.
- Requiere versiones concretas de librerias (`transformers` 5.26.0, `flash-linear-attention` 0.6.1) y GPU posterior a la T4, lo que limita entornos antiguos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Holo-3.1-0.8B, cuya licencia no se detalla en la informacion disponible.
- No se documentan sesgos especificos, longitud de contexto ni comportamiento fuera de los seis idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Modelo base Holo-3.1-0.8B: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
