# dryson/redmask-coder

## Resumen

redmask-coder es un adaptador LoRA de ajuste por instrucciones (instruction-tuned) publicado por el usuario dryson en Hugging Face, orientado a tareas de generacion de codigo con enfasis en escenas 3D de Three.js. No se trata de un modelo completo, sino de un adaptador PEFT (0,2 GB) que debe cargarse sobre un modelo base que el autor ha decidido no publicar en la model card. El repositorio se creo y actualizo en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

El adaptador se entreno con QLoRA de 4 bits (formato NF4 con doble cuantizacion), rango 32, alpha 64 y dropout 0,05, sobre un unico GPU T4, aplicando el ajuste solo a las proyecciones de atencion y MLP del transformer de lenguaje, excluyendo los componentes de vision. El conjunto de datos declarado contiene 89.617 ejemplos de instruccion procedentes de datasets publicos de escenas 3D de Three.js, escenas Kawaii 3D ThreeJS, datos de instrucciones de Python y el dataset `dryson/zet-1-data-v4`.

Su relevancia es limitada y muy especifica: resulta de interes para quien necesite un ajuste fino ligero sobre un modelo base no identificado para generar codigo de Three.js, pero la ausencia del nombre del modelo base, de licencia, de idiomas declarados y de cualquier resultado de evaluacion hace que su uso en produccion requiera una validacion previa exhaustiva. No se dispone de informacion sobre arquitectura, parametros ni longitud de contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer de lenguaje no identificado; se excluyen componentes de vision |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base no se publica) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits (NF4, doble cuantizacion); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 con dropout 0,05, entrenado en precision de 4 bits mediante QLoRA (NF4 con doble cuantizacion). El ajuste se aplico exclusivamente a las proyecciones de atencion y MLP del componente de lenguaje del modelo base; los modulos de vision quedaron fuera del entrenamiento, por lo que el adaptador no aporta capacidades visuales nuevas. El entrenamiento se realizo en una sola GPU T4, lo que situa el coste computacional en el rango de un ajuste fino ligero y accesible.

Los datos de entrenamiento declarados suman 89.617 ejemplos de instruccion, compuestos por datasets publicos de escenas 3D de Three.js, escenas Kawaii 3D ThreeJS, datos de instrucciones de Python y el dataset propio `dryson/zet-1-data-v4`. No se especifica el numero de tokens, la composicion exacta por fuente, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion posteriores al ajuste supervisado. Tampoco se detalla el modelo base, lo que impide reconstruir la arquitectura subyacente, su ventana de contexto o su tokenizador.

## Capacidades

- Generacion de codigo orientada a escenas 3D con Three.js: el dataset de entrenamiento esta dominado por ejemplos de escenas 3D, lo que sugiere especializacion en ese dominio.
- Generacion de codigo Python: incluye datos de instrucciones de Python en el conjunto de entrenamiento.
- Ajuste por instrucciones: el adaptador se entreno con formato de instruccion, por lo que se espera que responda a prompts conversacionales usando la plantilla de chat del modelo base.
- Soporte de tool calling / function calling: no disponible; no se declara en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se declara.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; los componentes de vision quedaron excluidos del entrenamiento del adaptador.

## Casos de uso

- Generacion de escenas Three.js en prototipado: el adaptador puede producir codigo de escenas 3D (geometrias, materiales, luces, camaras) a partir de descripciones en lenguaje natural, aprovechando que el dataset de entrenamiento se centra en ese dominio; requiere cargar el modelo base en 4 bits y adjuntar el adaptador.
- Asistente de codigo para proyectos de visualizacion 3D: integrado en un editor o IDE, puede sugerir fragmentos de codigo Three.js para construir o modificar escenas, siempre que el modelo base aporte la ventana de contexto suficiente.
- Generacion de codigo Python en tareas auxiliares: al incluir datos de instrucciones de Python, puede emplearse para completar funciones o scripts en ese lenguaje, aunque sin garantias de calidad al no haber benchmarks publicados.
- Ajuste fino adicional sobre dominio propio: al ser un adaptador LoRA de rango 32, puede servir como punto de partida para un segundo ajuste con datos propios de un estudio de desarrollo 3D, reutilizando la infraestructura PEFT.
- Experimentacion e investigacion: util para estudiar el efecto de un ajuste QLoRA ligero (una T4, 4 bits) sobre un modelo base no revelado en una tarea concreta, comparando el comportamiento con y sin adaptador.
- Educacion y demos de Three.js: puede emplearse en entornos de demostracion para generar ejemplos de escenas 3D didacticas, con la advertencia de que la ausencia de evaluacion exige revision manual del codigo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo, ya que el modelo base no se identifica. El adaptador en si ocupa 0,2 GB en disco y se suma a la memoria necesaria para el modelo base.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una unica T4, lo que sugiere que el ajuste fue viable en hardware de gama media, pero no implica requisitos de inferencia concretos.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano y la cuantizacion del modelo base, que no se publica.
- Opciones de despliegue: al ser un adaptador PEFT, requiere un cargador compatible con PEFT (por ejemplo, la libreria `peft` de Hugging Face) sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada, y la identidad del modelo base es desconocida, lo que impide establecer una comparacion de parametros, contexto, rendimiento o licencia con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: no puede usarse de forma autonoma; requiere el modelo base, cuyo nombre no se publica, lo que dificulta la reproducibilidad.
- Ausencia de licencia declarada: no se especifican condiciones de uso comercial, lo que supone un riesgo legal para produccion.
- Sin idiomas declarados: se desconoce el soporte multilingue real del modelo base y del adaptador.
- Sin benchmarks ni evaluacion publicada: no hay evidencia cuantitativa de calidad, y el autor no reclama puntuaciones.
- Riesgo de alucinacion: como cualquier modelo generativo de codigo, puede producir APIs inexistentes o codigo Three.js incorrecto; requiere revision y pruebas.
- Sesgos desconocidos: no se documenta la composicion demografica ni la procedencia detallada de los datos, mas alla de las fuentes citadas.
- Componentes de vision excluidos: el adaptador no mejora ni entrena las capacidades visuales del modelo base.
- Fecha de creacion futura (diciembre de 2026) y cero descargas: la madurez y validacion por la comunidad son inexistentes en el momento de la consulta.
- Dependencia de la plantilla de chat del modelo base: un uso incorrecto de la plantilla puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/redmask-coder
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/redmask-coder-data
