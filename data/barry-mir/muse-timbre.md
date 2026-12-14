# barry-mir/muse-timbre

## Resumen

MuseTimbre es un conjunto de pesos de modulos de control entrenados para la transferencia de timbre zero-shot en audio musical. Lo desarrollan Yuan-Chiao Cheng (Music Informatics Group, Georgia Institute of Technology) y Zhiyao Duan (University of Rochester), y se publica bajo el identificador `barry-mir/muse-timbre` en Hugging Face. El modelo permite transferir el timbre de una fuente de audio a una pieza musical generada, controlando un generador musical congelado (Stable Audio 3 Medium) mediante capas de atencion cruzada sobre el tono (pitch) y proyecciones de timbre con normalizacion adaptativa (AdaLN).

El repositorio contiene unicamente las partes entrenables: el codificador de tono, las capas de cross-attention de pitch, la proyeccion de timbre, las capas AdaLN y un codificador de audio LAION-CLAP afinado, con aproximadamente 420 millones de parametros y 1,7 GB de peso. El backbone generador (Stable Audio 3 Medium) y el checkpoint musical de LAION-CLAP no se incluyen y deben obtenerse por separado, lo que condiciona el despliegue. La relevancia actual reside en que propone una via de control ligera sobre modelos generativos de audio congelados, sin reentrenar el generador completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulos de control sobre generador de difusion congelado (Stable Audio 3 Medium): pitch encoder, cross-attention de pitch, proyeccion de timbre y capas AdaLN, mas codificador LAION-CLAP afinado |
| Parametros totales | Aproximadamente 420 M (solo partes entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | MIT para los pesos de este repositorio; el backbone Stable Audio 3 Medium tiene licencia propia |
| Formato de pesos | PyTorch (`musetimbre_v1.pt`) |

## Arquitectura y entrenamiento

MuseTimbre no es un modelo generativo autonomo, sino un conjunto de modulos de control entrenados sobre un generador musical de difusion congelado. La propuesta tecnica consiste en inyectar informacion de tono mediante capas de cross-attention y modular la generacion con proyecciones de timbre y capas AdaLN, de modo que el timbre de una referencia pueda trasladarse a la salida sin modificar los pesos del backbone. El codificador de audio LAION-CLAP se afina para extraer representaciones de timbre utiles para la transferencia.

El articulo asociado (arXiv:2609.30548) se titula "MuseTimbre: Zero-Shot Timbre Transfer by Controlling a Frozen Music Generator". La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible en el material proporcionado. El peso publicado corresponde a la version `musetimbre_v1.pt`.

## Capacidades

- Transferencia de timbre zero-shot: aplica el timbre de una referencia de audio a una pieza musical generada sin reentrenamiento por instancia.
- Control de pitch mediante capas de cross-attention dedicadas.
- Generacion musical condicionada a traves del backbone de difusion Stable Audio 3 Medium (no incluido en el repositorio).
- Extraccion de representaciones de audio y timbre mediante el codificador LAION-CLAP afinado.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta soporte multilingue ni modo de razonamiento.

## Casos de uso

- Prototipado de produccion musical: aplicar el timbre de un instrumento de referencia a una pista generada para explorar variaciones de arreglo antes de una grabacion real, aprovechando que el control es zero-shot y no requiere reentrenar el generador.
- Diseno de sonido para videojuegos: generar variaciones de un mismo motivo musical con el timbre de distintos instrumentos o sintetizadores, manteniendo la estructura de pitch controlada por las capas de cross-attention.
- Investigacion en sintesis musical: usar los modulos como banco de pruebas para estudiar como un generador de difusion congelado responde a senales de control de timbre y pitch.
- Creacion de datasets aumentados: transformar piezas existentes con timbres nuevos para ampliar corpus de entrenamiento en tareas de clasificacion o separacion de fuentes.
- Demos interactivas de transferencia de timbre: desplegar una interfaz que reciba una referencia de audio y una pieza y devuelva la version con timbre transferido, apoyandose en el script de inferencia del repositorio de codigo.
- Educacion y divulgacion: ilustrar conceptos de difusion, cross-attention y normalizacion adaptativa en cursos de procesamiento de audio, dado que los modulos entrenables son ligeros (420 M) frente al backbone congelado.
- Integracion en pipelines de produccion musical asistida: incorporar el control de timbre como etapa opcional en un flujo de generacion con Stable Audio 3 Medium, siempre que se cumplan las condiciones de licencia del backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos publicados ocupan 1,7 GB (aproximadamente 420 M de parametros), pero la inferencia completa exige cargar tambien el backbone Stable Audio 3 Medium y el checkpoint LAION-CLAP, no incluidos; sus requisitos de VRAM no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone de difusion que se utilice.
- Opciones de despliegue: el repositorio de codigo incluye un script de inferencia que descarga automaticamente `musetimbre_v1.pt` en el primer uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de transferencia de timbre zero-shot ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El repositorio no es autocontenido: faltan el backbone Stable Audio 3 Medium (Stability AI) y el checkpoint musical de LAION-CLAP, que deben obtenerse por separado.
- La licencia MIT cubre solo los pesos de este repositorio; el uso del backbone Stable Audio 3 Medium queda sujeto a su propia licencia, que debe revisarse antes de un uso comercial.
- No hay informacion sobre sesgos, calidad de la transferencia ni comportamiento fuera de dominio.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluaciones cuantitativas, lo que impide estimar fiabilidad en produccion.
- El modelo es de audio; no debe esperarse soporte de texto, codigo ni capacidades multimodales de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- Riesgo de alucinacion en el sentido de artefactos o resultados no fieles a la referencia de timbre: no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/barry-mir/muse-timbre
- Paper: https://arxiv.org/abs/2609.30548
- Codigo y uso: https://github.com/barry-mir/muse-timbre
- Ejemplos de audio: https://barry-mir.github.io/muse-timbre-demo/
