# mgreenwood1/OpenSCAD-Code-Qwen3.5-Preview-4bit-mlx

## Resumen

OpenSCAD-Code-Qwen3.5-Preview-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview, que a su vez es un ajuste fino de Qwen/Qwen3.5-9B orientado a la generacion de codigo OpenSCAD (texto a CAD parametrico). El modelo resultante tiene aproximadamente 4,7 GB de pesos, frente a los 19,3 GB del original en bf16, lo que lo hace apto para inferencia en dispositivo (iPhone y Apple silicon) mediante MLX Swift y la libreria MLXLLM.

La conversion la firma mgreenwood1 con el comando `mlx_lm.convert -q --q-bits 4 --q-group-size 64`, es decir, 4 bits con grupo de 64 y aproximadamente 4,5 bits efectivos por peso. Se distribuye bajo licencia Apache-2.0, heredada de los modelos base, y es solo texto: la torre de vision del modelo original no se incluye en esta conversion.

Es relevante porque permite ejecutar localmente, sin GPU dedicada, un modelo especializado en generar ficheros `.scad` a partir de descripciones en lenguaje natural, algo util para prototipado rapido de piezas imprimibles en 3D. Se trata de un modelo preview: el propio autor advierte de que la salida puede contener errores de sintaxis o geometricos, por lo que conviene compilar e inspeccionar el `.scad` antes de imprimir. El modelo razona antes de responder y emplea etiquetas think que deben eliminarse antes de usar el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), conversion MLX cuantizada |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, grupo de 64, aproximadamente 4,5 bits por peso |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer de la familia Qwen 3.5, sobre el que prithivMLmods aplico un ajuste fino para la tarea texto-a-OpenSCAD. Esta version de mgreenwood1 no reentrena el modelo: solo lo convierte a MLX con cuantizacion de 4 bits (grupo de 64), reduciendo el peso de 19,3 GB en bf16 a unos 4,7 GB. La conversion elimina la torre de vision, por lo que el resultado es estrictamente texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el ajuste. La unica innovacion documentada en esta ficha es el propio proceso de cuantizacion MLX para despliegue en dispositivo, junto con el modo de razonamiento previo a la respuesta (etiquetas think) heredado del modelo original.

## Capacidades

- Generacion de codigo OpenSCAD a partir de descripciones en lenguaje natural (texto a CAD parametrico).
- Razonamiento previo a la respuesta mediante etiquetas think, que deben eliminarse antes de usar el codigo generado.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidades de codigo heredadas de Qwen3.5-9B, aunque no documentadas especificamente para esta conversion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision: no incluida (la torre de vision se elimino en la conversion).
- Audio: no soportado.

## Casos de uso

- Prototipado de piezas imprimibles en 3D: el usuario describe una pieza (por ejemplo, "un cubo de 30 mm con un agujero de 10 mm en el centro") y el modelo devuelve un fichero `.scad` listo para compilar con OpenSCAD; encaja por su especializacion en texto-a-OpenSCAD.
- Iteracion CAD en local sin conexion: al ejecutarse con MLX en Apple silicon o iPhone, permite refinar geometrias en entornos sin acceso a la nube ni GPU dedicada.
- Educacion y aprendizaje de CAD parametrico: util para generar ejemplos de codigo OpenSCAD que el estudiante puede modificar y compilar, aprovechando que el modelo razona antes de responder.
- Generacion de variantes parametricas: a partir de una descripcion base, producir codigo con parametros (dimensiones, taladros, chaflanes) que luego se ajustan manualmente en el `.scad`.
- Integracion en flujos de impresion 3D: el `.scad` generado se compila a STL y se valida antes de imprimir; el aviso del autor sobre errores de sintaxis o geometricos obliga a incluir un paso de compilacion e inspeccion.
- Asistencia a disenadores sin experiencia en programacion: traducir una idea descrita en texto a codigo CAD editable, reduciendo la barrera de entrada a OpenSCAD.
- Pruebas de concepto en movil: gracias al tamano de 4,7 GB y a MLX Swift, se puede prototipar una app de generacion CAD en iPhone sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan unos 4,7 GB; el consumo total en inferencia sera superior por el estado de activaciones y cache KV, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta pensado para MLX en Apple silicon (M-series) e iPhone mediante MLX Swift.
- Cabe en GPU de consumo: no hay datos especificos; el formato MLX esta orientado a hardware Apple, no a CUDA.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm generate`) y MLX Swift con `MLXLLM`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview-4bit-mlx (este) | no disponible (pesos 4,7 GB) | no disponible | Texto a OpenSCAD, MLX 4 bits | Apache-2.0 | Hugging Face |
| prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview | no disponible (pesos 19,3 GB en bf16) | no disponible | Texto a OpenSCAD, incluye vision | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.5-9B | 9B (segun denominacion) | no disponible | Modelo generalista base | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preview: la salida puede contener errores de sintaxis o geometricos; es obligatorio compilar e inspeccionar el `.scad` antes de imprimir.
- El bloque de etiquetas think debe eliminarse antes de usar el codigo generado.
- Solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Solo texto: no incluye la torre de vision del modelo original.
- Riesgo de alucinacion en geometrias y en APIs de OpenSCAD no verificadas; no hay datos de sesgos publicados.
- Licencia Apache-2.0 permite uso comercial, pero se hereda de los modelos base y conviene verificar las condiciones del modelo original y de Qwen3.5-9B.
- Formato MLX: no es directamente portable a ecosistemas CUDA (vLLM, llama.cpp); requiere hardware Apple o conversion adicional.
- No hay informacion sobre longitud de contexto, por lo que no se puede garantizar el manejo de descripciones largas o conversaciones multi-turno extensas.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano ni VRAM a partir de el.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mgreenwood1/OpenSCAD-Code-Qwen3.5-Preview-4bit-mlx
- Modelo base del ajuste fino: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio MLX: https://github.com/ml-explore/mlx
