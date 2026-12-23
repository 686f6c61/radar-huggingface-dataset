# greycat111/L2WM-TwoRoom

## Resumen

L2WM-TwoRoom es un checkpoint de un modelo del mundo (world model) orientado a planificacion visual, desarrollado por Yupu Yao y Lu Cheng (Pennsylvania State University) en el marco del proyecto L2WM, cuyo articulo asociado se titula "The Geometry of Action-Induced Change in World Models". El modelo predice transiciones de estado visual en el entorno TwoRoom, un escenario de navegacion y planificacion en dos habitaciones.

Tecnicamente, mantiene un estado latente de 192 dimensiones que se actualiza mediante un operador de rango 32 dependiente del historial, con cuatro cabezas de salida. El checkpoint corresponde a la epoca 10 del entrenamiento en PyTorch y el predictor consume tres estados latentes y cinco controles de entorno por bloque de accion. No es un modelo de lenguaje: es un componente de investigacion para modelado del mundo y planificacion visual, con un repositorio de pesos de 0,0 GB y sin pipeline declarado en Hugging Face.

Su relevancia es acotada al ambito de investigacion en world models: el proyecto publica cuatro checkpoints (uno de ellos este) y codigo de evaluacion en GitHub, pero no ofrece datos de licencia, idiomas ni metricas publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente con operador dependiente del historial de rango 32 y cuatro cabezas; estado latente de 192 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el predictor usa tres estados latentes y cinco controles de entorno por bloque de accion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/estado visual, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionary (`weights.pt`) mas `config.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de world model latente: representa el estado visual en un vector de 192 dimensiones y lo actualiza mediante un operador de rango 32 cuya aplicacion depende del historial de estados y acciones. La prediccion se reparte en cuatro cabezas, y la entrada por bloque de accion combina tres estados latentes con cinco controles de entorno. El checkpoint distribuido corresponde a la epoca 10 del entrenamiento.

No se dispone de informacion sobre el numero de tokens o pasos de entrenamiento, la composicion del dataset TwoRoom, ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de este tipo). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion declarada es el propio operador de rango 32 dependiente del historial.

## Capacidades

- Prediccion de transiciones de estado visual en el entorno TwoRoom.
- Mantenimiento de un estado latente de 192 dimensiones actualizado de forma dependiente del historial.
- Procesamiento de bloques de accion con tres estados latentes y cinco controles de entorno como entrada.
- Cuatro cabezas de salida para la prediccion (contenido concreto de cada cabeza no disponible).
- Planificacion visual en el marco del proyecto L2WM.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Capacidades especiales (modo thinking, vision, audio): vision implicita en la prediccion de estado visual; no se declaran otras.

## Casos de uso

- Investigacion en world models: usar el checkpoint para reproducir o extender los experimentos del articulo "The Geometry of Action-Induced Change in World Models", evaluando la calidad de las transiciones predichas en TwoRoom con `eval.py`.
- Planificacion visual en entornos simulados: emplear el predictor para simular el resultado de secuencias de acciones en TwoRoom y seleccionar planes que alcancen un estado objetivo antes de ejecutarlos en el entorno real.
- Estudio de operadores latentes de bajo rango: analizar como el operador de rango 32 dependiente del historial modela cambios inducidos por acciones, comparando con variantes de mayor rango.
- Linea base para nuevos checkpoints: servir como referencia (epoca 10) frente a los otros tres checkpoints de la coleccion L2WM para medir el efecto del entrenamiento y de la configuracion.
- Aprendizaje por refuerzo basado en modelo: integrar el predictor como simulador interno para generar rollouts sinteticos en TwoRoom y reducir las interacciones con el entorno.
- Docencia y reproduccion cientifica: ilustrar en cursos o talleres de aprendizaje profundo como se estructura un world model latente con estado de 192 dimensiones y actualizacion condicionada por el historial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un checkpoint pequeno, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del repositorio es probable que quepa en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: evaluacion mediante el script `eval.py` del proyecto L2WM con PyTorch; no se declaran servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L2WM-TwoRoom | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints L2WM | no disponible | no disponible | no disponible | no disponible | Coleccion L2WM en Hugging Face (tres checkpoints adicionales) |
| Alternativas externas de world models | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de investigacion entrenado en un unico entorno (TwoRoom), su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las transiciones visuales predichas pueden divergir del entorno real; no se publican metricas de error.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; su entrada se limita a tres estados latentes y cinco controles de entorno por bloque de accion.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir uso comercial permitido.
- Caveats para produccion: es un checkpoint de epoca 10 sin pipeline declarado, con 0 descargas y 0 likes; requiere descargar pesos y configuracion en el mismo directorio y ejecutar la evaluacion desde la raiz del proyecto L2WM con el dataset TwoRoom instalado.
- El nombre del proyecto aparece con caracteres corruptos en la model card ("L?WM"); conviene verificar la denominacion exacta en el repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/greycat111/L2WM-TwoRoom
- Coleccion L2WM (cuatro checkpoints): https://huggingface.co/collections/greycat111/l2wm-6b2c0234d4088ad35e103a13
- Codigo del proyecto: https://github.com/yupuyao/l2wm
- Articulo asociado: "The Geometry of Action-Induced Change in World Models", Yupu Yao y Lu Cheng, Pennsylvania State University (sin URL disponible en la informacion proporcionada)
