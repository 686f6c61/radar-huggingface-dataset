# flarewick/xlerobot-fold-towel-xvla-skill-2-20261208-20k

## Resumen

XLeRobot towel folding · X-VLA · Skill 2 es un checkpoint de politica robotica (vision-language-action, VLA) obtenido mediante fine-tuning supervisado del modelo base `lerobot/xvla-base` sobre 50 demostraciones bimuales de una tarea concreta: doblar por la mitad una toalla ya doblada. Lo publica el usuario `flarewick` en Hugging Face y esta pensado para ejecutarse con la libreria LeRobot, no como modelo de lenguaje general.

El modelo recibe una instruccion de tarea en lenguaje natural (en las demostraciones, la frase en chino "将对折后的毛巾再对折"), tres flujos de imagen RGB (camara superior, muneca izquierda y muneca derecha) y un vector de estado articular de 12 dimensiones, y produce acciones de 12 dimensiones. Es, por tanto, un modelo de control motor de extremo a extremo para un robot bimual, no un asistente conversacional.

Con 879,7 millones de parametros y un repositorio de 1,8 GB, el checkpoint incluye pesos en safetensors, tokenizer y ficheros de procesador para inferencia con LeRobot. Su relevancia es la de un ejemplo de especializacion de un VLA generico en una habilidad muy acotada mediante 20.000 pasos de entrenamiento, un patron habitual en robotica de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (X-VLA) para control robotico bimual; detalles internos no disponibles |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a politica de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (instruccion de entrenamiento en chino: "将对折后的毛巾再对折") |
| Licencia | no disponible en la model card; los pesos upstream de X-VLA y el tokenizer BART se declaran Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El checkpoint deriva de `lerobot/xvla-base`, un modelo de la familia X-VLA orientado a vision-language-action. La politica consume como entrada una instruccion textual, tres imagenes RGB (camara superior y las dos camaras de muneca) y un estado articular de 12 dimensiones, y emite acciones de 12 dimensiones. El repositorio incluye tokenizer y processor junto a los pesos, lo que indica un pipeline de preprocesado multimodal con tokenizacion de la instruccion.

El entrenamiento consistio en un fine-tuning de 20.000 pasos sobre 50 demostraciones bimuales de la habilidad "doblar una toalla ya doblada por la mitad". No se especifican en la informacion disponible el numero de tokens, la composicion del dataset mas alla de esas 50 demostraciones, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en politicas de imitacion). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Control robotico bimual: genera acciones de 12 dimensiones a partir de estado articular y observaciones visuales.
- Seguimiento de instrucciones en lenguaje natural: la politica condiciona su comportamiento a una instruccion textual de tarea.
- Fusion multimodal: integra tres vistas RGB (superior, muneca izquierda, muneca derecha) con el estado proprioceptivo.
- Ejecucion de una habilidad especializada: doblar por la mitad una toalla previamente doblada.
- Inferencia via LeRobot: compatible con el ecosistema de la libreria, incluyendo tokenizer y processor empaquetados.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible; es una politica de imitacion de horizonte corto.
- Capacidades multilingues: no disponibles; la unica instruccion documentada esta en chino.
- Modo thinking, vision generativa, audio: no disponibles.

## Casos de uso

- Automatizacion de tareas de plegado en laboratorio: el checkpoint se carga en LeRobot y se ejecuta sobre el robot XLeRobot para reproducir la habilidad entrenada, sirviendo como referencia de politica especializada.
- Punto de partida para fine-tuning adicional: al derivar de `lerobot/xvla-base`, puede reentrenarse con nuevas demostraciones para variantes de la tarea (otros tejidos, otras orientaciones) reutilizando el pipeline.
- Evaluacion de pipelines de imitacion: util para comparar el efecto del numero de pasos (20.000) y del numero de demostraciones (50) en la calidad de la politica.
- Docencia e investigacion en VLA: ejemplo reproducible de como adaptar un modelo vision-language-action generico a una habilidad concreta con recursos modestos.
- Pruebas de integracion con LeRobot: validacion de carga de checkpoint, tokenizer y processor en entornos de simulacion o hardware real.
- Generacion de datos sinteticos de manipulacion: las trayectorias producidas pueden servir como referencia o aumento de dataset para entrenar otras politicas.
- Benchmark interno de robustez visual: al usar tres camaras, permite estudiar el impacto de oclusiones o cambios de iluminacion en la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 879,7 millones de parametros en safetensors (probablemente FP32 o BF16), la inferencia requiere del orden de 2 a 4 GB de VRAM, aunque no se especifica en la model card.
- GPU recomendadas: no disponibles; por tamano, una GPU consumer moderna (RTX 3060 en adelante) seria suficiente en teoria, pero no hay confirmacion del autor.
- Cabe en GPU consumer: probablemente si, dado el tamano, aunque no esta verificado.
- Opciones de despliegue: LeRobot (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-xvla-skill-2-20261208-20k | 879,7 M | no aplica | Plegado de toalla bimual | no disponible | Hugging Face |
| lerobot/xvla-base | no disponible | no aplica | VLA generico (base) | Apache 2.0 (upstream) | Hugging Face |
| Otros checkpoints X-VLA de LeRobot | no disponible | no aplica | Manipulacion diversa | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: la politica solo se ha entrenado para una habilidad concreta ("doblar una toalla ya doblada por la mitad"); fuera de ese dominio su comportamiento es impredecible.
- Dataset muy reducido: 50 demostraciones bimuales limitan la generalizacion ante variaciones de objeto, iluminacion o posicion inicial.
- Idioma: la unica instruccion documentada esta en chino; no hay evidencia de que responda correctamente a instrucciones en castellano u otros idiomas.
- Licencia: la model card no especifica licencia para este checkpoint; solo se indica que los pesos upstream y el tokenizer BART son Apache 2.0, lo que deja dudas sobre el uso comercial del fine-tuning.
- Sesgos: no documentados; en robotica de imitacion, los sesgos provienen de las demostraciones y pueden reproducir trayectorias suboptimas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de acciones erroneas o inseguras en hardware real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito de la tarea ni comparacion con alternativas.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; conviene probarlo en simulacion antes de desplegarlo en un robot fisico.
- Requisitos de seguridad: al controlar un robot bimual, deben establecerse limites de par, paradas de emergencia y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-xvla-skill-2-20261208-20k
- Modelo base X-VLA: https://huggingface.co/lerobot/xvla-base
- Tokenizer BART referenciado: https://huggingface.co/facebook/bart-large
- Dataset de entrenamiento: https://huggingface.co/datasets/sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208
- Licencia upstream (referenciada en el repo): LICENSE.upstream.txt
