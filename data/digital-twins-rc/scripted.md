# digital-twins-rc/scripted

## Resumen

`digital-twins-rc/scripted` es un repositorio publicado en Hugging Face por el equipo Digital Twin en el contexto del hackathon Reality Check. A pesar de estar etiquetado con el pipeline `robotics` y de contener pesos en formato safetensors, no se trata de un modelo neuronal entrenado: la model card indica explicitamente que la politica scripted basada en camara no carga ningun peso de red neuronal y que toda su logica y calibracion residen en el repositorio de codigo (`policy/scripted/`). El repositorio existe unicamente porque las reglas del hackathon exigen que cada envio tenga asociado un modelo publico y sin gating en Hugging Face, y el archivo `params.json` recoge los parametros principales de la politica.

Por tanto, no hay arquitectura de transformer, ni parametros entrenados, ni ventana de contexto, ni capacidades de generacion de lenguaje. El interes practico del repositorio es documental y de trazabilidad: permite reproducir la politica scripted asociada a una submission concreta y verificar sus parametros declarados. Cualquier evaluacion de rendimiento debe hacerse sobre el codigo de la politica y el entorno de simulacion o robot real, no sobre los pesos del repositorio.

El tamano del repositorio (35,1 GB) es notablemente superior al que cabria esperar de una politica scripted sin red neuronal, lo que sugiere la presencia de artefactos auxiliares (posiblemente datos, grabaciones o dependencias empaquetadas), aunque la informacion disponible no detalla su contenido. La licencia es Apache 2.0 y el repositorio no esta restringido por gating.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica scripted basada en camara (sin red neuronal; logica en `policy/scripted/`) |
| Parametros totales | no disponible (no hay pesos de red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (presente en el repo, contenido no detallado); `params.json` con parametros de la politica |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal. La model card afirma que la politica scripted no carga pesos de red neuronal y que su logica y calibracion completas viven en el repositorio de codigo bajo `policy/scripted/`. Se trata, por tanto, de una politica determinista o basada en reglas que consume observaciones de camara y produce acciones de control, presumiblemente en un entorno de manipulacion robotica del hackathon Reality Check.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni ninguna innovacion de inferencia (decodificacion especulativa, atencion lineal, etc.), porque el modelo no se entrena de la forma habitual en modelos de lenguaje. El archivo `params.json` registra los parametros principales de la politica, pero la informacion proporcionada no incluye su contenido.

## Capacidades

- Control robotico mediante una politica scripted basada en observaciones de camara, orientada al entorno del hackathon Reality Check.
- Reproducibilidad de la submission: la logica y la calibracion quedan versionadas en el repositorio de codigo.
- Declaracion de parametros de la politica a traves de `params.json`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision semantica en el sentido de un modelo multimodal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No incluye modo thinking, audio ni ninguna capacidad especial de modelos generativos.

## Casos de uso

- Reproduccion de resultados del hackathon: permite a los organizadores y a otros equipos recuperar la politica exacta asociada a la submission y verificar sus parametros declarados en `params.json`.
- Baseline de referencia para politicas aprendidas: al ser una politica scripted sin red neuronal, sirve como punto de comparacion minimo frente a politicas entrenadas con aprendizaje por refuerzo o imitacion en tareas de manipulacion con camara.
- Auditoria de calibracion: el codigo en `policy/scripted/` documenta la calibracion, lo que facilita revisar como se transforman las observaciones de camara en acciones de control.
- Docencia y divulgacion: util para explicar la diferencia entre una politica basada en reglas y una politica neuronal en robotica, usando un caso real publicado.
- Integracion en pipelines de evaluacion: el repositorio puede descargarse y combinarse con el codigo de la politica para ejecutar pruebas en simulacion antes de trasladarlas a un robot fisico.
- Trazabilidad de artefactos: al estar bajo licencia Apache 2.0 y sin gating, puede archivarse como evidencia de una submission concreta en procesos de revision o replicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no cargar pesos de red neuronal, la inferencia depende del codigo de la politica y del entorno de simulacion o del robot.
- GPU recomendadas: no disponible; el repositorio no especifica requisitos de GPU.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto; el despliegue se realiza ejecutando el codigo de `policy/scripted/`.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 35,1 GB, por lo que la descarga y el almacenamiento local requieren espacio en disco considerable, independientemente de la VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| digital-twins-rc/scripted | Politica scripted basada en camara | No aplica (sin red neuronal) | No aplica | Apache 2.0 | Hugging Face, sin gating |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otras politicas scripted publicadas en el mismo hackathon ni sobre modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no debe evaluarse con metricas como MMLU, HumanEval o GSM8K.
- La model card advierte de que no hay pesos de red neuronal; cualquier expectativa de inferencia neuronal sobre este repositorio es incorrecta.
- La logica real reside en el repositorio de codigo (`policy/scripted/`), no en Hugging Face; sin acceso a ese codigo, el repositorio por si solo no permite ejecutar la politica.
- El contenido concreto de los 35,1 GB del repositorio no esta detallado en la informacion disponible, lo que dificulta estimar su utilidad mas alla de la submission.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero la idoneidad para produccion depende del codigo de la politica y de las condiciones del hackathon, no del repositorio en si.
- No se documentan garantias de robustez, seguridad ni generalizacion a entornos distintos del usado en Reality Check.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digital-twins-rc/scripted
- Repositorio de codigo de la politica: referenciado en la model card como `policy/scripted/`, sin URL publica en la informacion disponible
- Hackathon Reality Check: no disponible enlace en la informacion proporcionada
