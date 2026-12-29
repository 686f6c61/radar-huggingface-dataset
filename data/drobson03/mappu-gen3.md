# drobson03/mappu-gen3

## Resumen

Mappu Gen3 (repositorio `drobson03/mappu-gen3`, paquete `drobson03/mappu`) es un modelo generativo autoregresivo que produce beatmaps completos de osu!standard a partir de audio, desarrollado por drobson03 y publicado bajo licencia MIT. El modelo toma una cancion completa y genera de forma secuencial los objetos del mapa (circulos, sliders y spinners) junto con el ritmo, la espaciado polar, el angulo de giro y los puntos de control de curvas de Bezier.

La arquitectura combina un codificador de audio HPSS estereo a dos escalas (un Conformer de ventana deslizante fina y un Transformer de rejilla de tiempos global sobre la cancion), un decodificador externo causal y un subdecodificador de micro-tokens que predice los atributos concretos de cada objeto. El backbone tiene 124.974.136 parametros y el repositorio ocupa 1,0 GB.

Su relevancia ahora es que se trata de un modelo especializado y autocontenido —sin dependencias de autenticacion externa en el modo por defecto, con pesos safetensors y exportacion ONNX— que permite generar mapa automatico con control de dificultad mediante star rating (parametro `--sr`) y estilos condicionados por etiquetas de la comunidad osu!.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio HPSS estereo a dos escalas (Conformer deslizante + Transformer de beat-grid) + decodificador autoregresivo causal + subdecodificador de micro-tokens |
| Parametros totales | 124.974.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa la cancion completa mediante beat-grid global) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de audio, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (EMA exportado en `model.safetensors`), ONNX |

## Arquitectura y entrenamiento

El modelo parte de un backbone de 125M de parametros con dos ramas de codificacion de audio: un Conformer de ventana deslizante fina para la resolucion temporal local y un Transformer de rejilla de tiempos (beat grid) a escala de cancion completa, sobre audio estereo separado en armonico y percusivo (HPSS). A partir de esa representacion, un decodificador externo causal genera retroalimentadamente la secuencia de objetos, y un subdecodificador de micro-tokens predice el delta de ritmo, el tipo de objeto y nuevo combo, el espaciado polar y angulo de giro, el span, velocidad y repeticiones de sliders, y los controles de curva de Bezier cubica.

El preentrenamiento uso 204 shards de beatmaps de osu!standard del dataset `project-riz/osu-beatmaps`, evaluados con el `rosu-pp` de osu!lazer (star rating, aim y speed exactos), 79 etiquetas de la comunidad osu!std y condicionamiento por ID del mapper. Despues hubo un ajuste fino en dos etapas con mapas Ranked, Qualified y Loved locales puntuados con `rosu-pp`, exportando los pesos EMA en `model.safetensors`.

La validacion en 185 mapas RQL no vistos y la ablacion de modalidad se presentan en la model card. En modo spec-only (sin entradas auxiliares, valor por defecto) la perdida de validacion es 7,3738, ligeramente mejor que stems-only (7,3748) y full (7,3772). El modo por defecto no requiere autenticacion externa; los modos con separacion de fuentes o transcripcion dependen de BS-RoFormer o del modelo gateado `MuScriptor/muscriptor-small`.

## Capacidades

- Generacion autoregresiva de beatmaps de osu!standard completos a partir de un fichero de audio.
- Control de dificultad mediante star rating objetivo (`--sr`, ejemplo 5.5) y control de adherencia con CFG (`--cfg`, ejemplo 1.5).
- Condicionamiento por etiquetas de estilo de la comunidad osu! (`--default-style-tags`) y por ID de mapper.
- Prediccion de ritmo (deltas temporales), tipo de objeto (circulo, slider, spinner) y nuevo combo.
- Generacion de geometria de sliders: espaciado polar, angulo de giro, span, velocidad, repeticiones y puntos de control de curva de Bezier cubica.
- Inferencia sin autenticacion externa en modo spec-only y sin ficheros pickle.
- Exportacion de los pesos a ONNX ademas de safetensors.

## Casos de uso

- Generacion asistida de mapas para creadores: dado un MP3, el modelo produce un mapa completo de osu!standard ajustable a un star rating objetivo mediante `mappu generate song.mp3 --sr X`, lo que reduce el trabajo manual inicial de mappeo.
- Prototipado rapido de beatmaps en herramientas comunitarias: el control por etiquetas de estilo (`--default-style-tags`) permite explorar variantes por estilo sin reentrenar.
- Investigacion en generacion musical condicionada por audio: el codigo y los pesos permiten estudios comparados de codificadores HPSS y decodificadores autoregresivos con una metrica objetiva como `rosu-pp`.
- Pipelines de curacion automatica: la evaluacion interna con `rosu-pp` (star rating, aim, speed) se puede usar para filtrar mapas generados antes de revision humana.
- Integracion en aplicaciones web o de escritorio: el repo incluye exportacion ONNX y pesos safetensors sin pickle, faciles de embarcar en un servicio de servidor o cliente.
- Experimentacion con control de mappers: el condicionamiento por ID del mapper permite analizar como el modelo imita el estilo de mapeadores concretos.

## Benchmarks y rendimiento

Resultados de validacion en 185 mapas RQL no vistos, extraidos de la model card:

| Modo de inferencia | val_loss | val_delta | val_type | val_dist | val_angle | val_curve | Auth externa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Spec-only (`--aux none`, por defecto) | 7,3738 | 0,0697 | 0,3323 | 2,3293 | 2,5385 | 1,7097 | No (rapido y sin gate) |
| Stems-only (`--aux stems`) | 7,3748 | 0,0698 | 0,3326 | 2,3295 | 2,5386 | 1,7096 | No (BS-RoFormer) |
| Full (`--aux full`) | 7,3772 | 0,0701 | 0,3331 | 2,3299 | 2,5390 | 1,7099 | Si (gated `MuScriptor/muscriptor-small`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; la evaluacion publicada es especifica del dominio osu!.

## Requisitos de hardware

- Backbone de 124.974.136 parametros (~125M): el repo ocupa 1,0 GB, por lo que la inferencia en precisión de 32 bits o 16 bits cabe en la mayoria de GPUs de consumo.
- GPU recomendadas: al no publicarse requisitos especificos, la model card no indica GPU concretas; por tamano es compatible con RTX 3060/4090 y tambien CPU, aunque los tiempos no se han documentado.
- Opciones de despliegue: pesos safetensors con `model.safetensors` y exportacion ONNX; la CLI oficial es `mappu generate` (repositorio GitHub `drobson03/mappu`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. El modo spec-only se describe como "rapido y sin gate" frente a los modos con modelos auxiliares.
- Requisitos adicionales: ninguno en modo por defecto; los modos stems-only y full dependen de modelos externos (BS-RoFormer y `MuScriptor/muscriptor-small` gateado, respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Mappu Gen3 (`drobson03/mappu-gen3`) | 124.974.136 | Cancion completa vía beat-grid global | val_loss 7,3738 (spec-only) | MIT | Hugging Face repo 1,0 GB, 73 descargas |
| Alternativas de generacion de beatmaps osu! | no disponible | no disponible | no disponible | no disponible | no disponible |

No dispongo de informacion verificada sobre otros modelos de generacion de beatmaps osu! para una comparativa cuantitativa; se indica "no disponible" para no inventar datos.

## Limitaciones y advertencias

- Es un modelo especifico de osu!standard; no genera otros modos de osu!, otros juegos de ritmo ni texto.
- Riesgo de alucinacion en el sentido de objetos estructuralmente validos pero poco jugables o mal ajustados al ritmo; la model card recomienda revision humana y evaluacion objetiva con `rosu-pp`.
- La model card pide uso responsable y declarar explicitamente el uso de IA en los beatmaps generados.
- El modo por defecto (spec-only) evita dependencias externas, pero los modos stems-only y full requieren modelos auxiliares, y `MuScriptor/muscriptor-small` es gateado, lo que puede bloquear el uso en entornos con autenticacion restringida.
- No se documentan sesgos de estilo ni cobertura de generos musicales; la validacion se hizo sobre 185 mapas RQL, lo que limita la garantia de generalizacion.
- No se publican requisitos de hardware ni cifras de latencia/throughput, por lo que el dimensionado de produccion debe medirse experimentalmente.
- Licencia MIT: permite uso comercial, pero conviene revisar la atribucion y la declaracion de uso de IA exigida por el autor y por las reglas de la comunidad osu!.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drobson03/mappu-gen3
- Repositorio GitHub: https://github.com/drobson03/mappu
- Dataset de preentrenamiento: `project-riz/osu-beatmaps`
- Modelo auxiliar gateado (modo full): `MuScriptor/muscriptor-small`
- Rosu-pp (evaluador usado): `rosu-pp` de osu!lazer
