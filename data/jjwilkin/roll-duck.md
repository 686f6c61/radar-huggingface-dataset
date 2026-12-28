# jjwilkin/roll-duck

## Resumen

Roll Duck es un modelo en formato ONNX publicado por el usuario jjwilkin, orientado a robótica y diseñado como controlador (agente) para el entorno MicroDuck Wipeout. Su función es pilotar un "duck" en dicho entorno combinando el ritmo y la temporización ("pace and timing") del Island Pilot con una habilidad entrenada de voltereta hacia delante ("trained forward roll") cuando detecta un hueco delante.

La model card es extremadamente mínima: una línea descriptiva y dos notas sobre sus sentidos ("course") y sus habilidades ("skills"). El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes en el momento de la consulta, y se creó el 24 de diciembre de 2026.

No se dispone de información sobre arquitectura, número de parámetros, contexto, dataset de entrenamiento, licencia ni idiomas. Es relevante únicamente como ejemplo de modelo de política para entornos de simulación/robótica basado en ONNX, sin métricas públicas que permitan evaluarlo frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card ni en los metadatos de Hugging Face. Los tags indican que se trata de un modelo `onnx` categorizado como `robotics`, dentro del ecosistema `microduck` / `microduck-wipeout`, pero no se especifica si se basa en una red neuronal de política, un modelo de lenguaje, un sistema de reglas o una combinación.

La descripción menciona que incorpora el "Island Pilot's pace and timing" y una "trained forward roll when a gap is ahead", lo que sugiere que el modelo fue construido o entrenado para replicar el comportamiento de otro controlador (Island Pilot) y añadir una habilidad específica de salto/voltereta ante huecos. Sin embargo, no se documentan el número de tokens, episodios, pasos de simulación, composición del dataset ni si hubo técnicas de RL, imitación o ajuste por preferencias.

## Capacidades

- Control de un agente ("duck") en el entorno MicroDuck Wipeout.
- Percepción declarada de la variable "course" (rumbo/curso) como entrada sensorial.
- Habilidad entrenada de voltereta hacia delante ("forward roll") ante la detección de un hueco.
- Ajuste de ritmo y temporización heredado del comportamiento del Island Pilot.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Integración en el Space MicroDuck Wipeout: el modelo puede cargarse como política ONNX para controlar al personaje dentro de la demo pública, sustituyendo o complementando al piloto original.
- Evaluación comparativa de controladores: usar Roll Duck como línea base frente a Island Pilot u otros agentes para medir cómo afecta añadir la voltereta entrenada al rendimiento en circuitos con huecos.
- Investigación en aprendizaje por imitación de habilidades: analizar cómo se combina un comportamiento base (pace/timing) con una habilidad puntual (roll) en un agente de simulación.
- Simulación educativa de robots con percepción limitada: servir como ejemplo reproducible de un controlador ONNX con una sola variable sensorial y una habilidad discreta.
- Pruebas de despliegue en tiempo real con ONNX Runtime: aprovechar el formato ONNX para ejecutar la política en CPU/GPU sin necesidad de frameworks adicionales, validando latencias en entornos interactivos.
- Punto de partida para fine-tuning o modificación: al ser un modelo pequeño (repo de 0.0 GB), puede clonarse y adaptarse para nuevos entornos MicroDuck o variantes del circuito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de pesos publicados es 0.0 GB, lo que sugiere un modelo muy pequeño, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente sí por el tamaño mínimo del repositorio, aunque no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (formato declarado `onnx`); otras opciones como vLLM, llama.cpp, Ollama o TGI no son aplicables o no constan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roll Duck (jjwilkin) | no disponible | no disponible | no disponible | no disponible | Hugging Face (ONNX) |
| Island Pilot (referencia citada en la card) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros agentes MicroDuck | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card es mínima y no documenta arquitectura, entrenamiento, sesgos, tasa de éxito ni métricas.
- No existe licencia explicada en los metadatos; el uso comercial queda en un limbo legal y debería consultarse con el autor.
- El modelo depende de un entorno concreto (MicroDuck Wipeout) y de la variable sensorial "course"; su comportamiento fuera de ese contexto no está garantizado.
- El repositorio aparece con 0 descargas y 0 likes y un tamaño de 0.0 GB, por lo que puede tratarse de un artefacto incompleto o muy reciente; conviene verificar que los archivos ONNX están realmente presentes antes de integrarlo.
- No se documenta seguridad, robustez ante distribuciones de entrada fuera del dominio ni comportamiento ante fallos del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/jjwilkin/roll-duck
- Space relacionado (MicroDuck Wipeout): https://huggingface.co/spaces/jjwilkin/microduck-wipeout
