# iamEtornam/bmoni-agent-functiongemma-litert

## Resumen

BMONI es un ajuste fino de FunctionGemma 270M IT, el modelo de Google especializado en llamadas a funciones y enrutamiento de agentes. Lo desarrolla el usuario iamEtornam y se distribuye como un unico fichero `functiongemma-ft-20261022.litertlm`, empaquetado para el runtime LiteRT-LM (antes TFLite) de Google. El objetivo declarado es actuar como enrutador de agentes en dispositivo ("on-device agent router"), es decir, decidir que herramienta o funcion invocar a partir de la peticion del usuario sin salir del terminal.

El modelo hereda la arquitectura y el tamano del base: 270 millones de parametros, contexto corto y licencia Gemma. Su interes practico no esta en el rendimiento bruto, sino en el formato de despliegue: un artefacto unico compilado para LiteRT-LM, pensado para ejecutarse en moviles, navegadores o dispositivos embebidos con requisitos de memoria muy bajos y sin dependencia de GPU de servidor.

Se trata de una build de prueba ("fine-tuned test build") publicada sin descargas ni documentacion tecnica adicional. No hay model card detallada, ni datos de entrenamiento, ni evaluaciones publicadas, por lo que la ficha se limita a lo verificable en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de FunctionGemma 270M IT; detalles no disponibles) |
| Parametros totales | 270 M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el artefacto distribuido es un `.litertlm` precompilado |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 1,1 GB |
| Modelo base | google/functiongemma-270m-it |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el dataset de ajuste fino, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Lo unico deducible es que parte de FunctionGemma 270M IT, un modelo de Google orientado a function calling, y que el resultado se ha convertido a LiteRT-LM, el formato de ejecucion de Google para inferencia en dispositivo.

La innovacion relevante no es arquitectonica sino de empaquetado: un unico fichero LiteRT-LM simplifica el despliegue en Android, ChromeOS o entornos embebidos, eliminando la necesidad de convertir pesos o gestionar tokenizadores por separado. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Enrutamiento de agentes: seleccion de herramientas o funciones a partir de la intencion del usuario, que es el proposito declarado del ajuste.
- Function calling: heredado de FunctionGemma 270M IT; el formato exacto de las llamadas no esta documentado en la model card.
- Generacion de texto basica y conversacion de un turno, limitada por el tamano del modelo.
- Ejecucion en dispositivo mediante LiteRT-LM, sin necesidad de servidor.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.
- Razonamiento multi-paso y agentes complejos: no documentados; el tamano de 270 M hace poco probable un rendimiento solido en tareas largas.

## Casos de uso

- Enrutador de intenciones en aplicaciones moviles: el modelo recibe la frase del usuario y devuelve la funcion a invocar (por ejemplo, abrir camara, enviar mensaje, consultar clima) sin enviar datos a la nube, gracias al empaquetado LiteRT-LM.
- Asistente de voz offline en dispositivos embebidos: integrado en un pipeline de ASR local, clasifica la transcripcion en una de las acciones disponibles del dispositivo.
- Automatizacion de tareas en navegador: con LiteRT-LM para Web, puede decidir que API del navegador llamar segun la orden del usuario, manteniendo la privacidad.
- Clasificacion de comandos en aplicaciones de accesibilidad: interpreta ordenes cortas y las mapea a acciones de la interfaz con latencia baja en CPU.
- Filtro previo en pipelines de agentes en servidor: como primera etapa barata que descarta peticiones que no requieren un modelo mayor, reduciendo coste por consulta.
- Prototipado de agentes con function calling: sirve para validar esquemas de herramientas y flujos de enrutamiento antes de escalar a modelos mayores con la misma interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el escenario principal; el modelo esta pensado para CPU y aceleradores integrados via LiteRT-LM. El repositorio ocupa 1,1 GB, lo que da una cota superior del espacio en disco necesario.
- GPU de servidor: no se especifican; el formato `.litertlm` no es directamente cargable en vLLM ni TGI.
- GPU de consumo: no disponible; el artefacto no esta pensado para CUDA.
- Despliegue: runtime LiteRT-LM (Android, Web, Linux embebido). No hay pesos en safetensors ni GGUF, por lo que llama.cpp, Ollama o vLLM no son opciones directas sin reconversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BMONI (este modelo) | 270 M | no disponible | LiteRT-LM | Gemma | Ajuste fino de prueba, sin benchmarks |
| google/functiongemma-270m-it | 270 M | no disponible | safetensors (presumiblemente) | Gemma | Modelo base oficial de Google |
| Qwen2.5-0.5B-Instruct | 500 M | 32 K | safetensors, GGUF | Apache 2.0 | Alternativa generalista con soporte amplio de runtimes |
| SmolLM2-360M-Instruct | 360 M | 8 K | safetensors, GGUF | Apache 2.0 | Enfoque en dispositivo, ecosistema llama.cpp |

La comparacion con FunctionGemma 270M IT es la mas directa: BMONI anade el empaquetado LiteRT-LM y un ajuste fino no documentado, pero pierde la portabilidad de los pesos originales. Frente a alternativas Apache 2.0, la licencia Gemma impone restricciones adicionales de uso comercial.

## Limitaciones y advertencias

- Build de prueba: el autor la describe como "fine-tuned test build", sin garantias de calidad ni evaluaciones.
- Cero descargas y documentacion minima: no hay evidencia publica de su comportamiento real.
- Sin datos de entrenamiento: se desconoce que datos se usaron para el ajuste, lo que impide evaluar sesgos.
- Riesgo de alucinacion en llamadas a funciones: con 270 M de parametros, es probable que invente nombres de herramientas o argumentos invalidos en esquemas complejos.
- Contexto e idiomas desconocidos: no se puede asumir soporte multilingue ni ventanas largas.
- Licencia Gemma Terms of Use: restricciones especificas para uso comercial y obligaciones de atribucion; revisar antes de produccion.
- Formato cerrado al ecosistema LiteRT-LM: no hay pesos reutilizables en otros runtimes, lo que limita la portabilidad y la inspeccion del modelo.
- Fecha de creacion en 2026 y actualizacion posterior: verificar que el artefacto no haya quedado obsoleto respecto al runtime LiteRT-LM actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamEtornam/bmoni-agent-functiongemma-litert
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
