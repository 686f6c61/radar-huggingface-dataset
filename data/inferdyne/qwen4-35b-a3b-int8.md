# inferdyne/Qwen4-35B-A3B-INT8

## Resumen

Qwen4-35B-A3B-INT8 es una cuantizacion a 8 bits del modelo Qwen/Qwen4-35B-A3B realizada por inferdyne, un tercero que no es el desarrollador original del modelo base. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. Esta version cuantizada almacena los tensores en un formato transformado y propietario, disenado especificamente para el motor de inferencia de inferdyne.

La relevancia de esta ficha es fundamentalmente critica: el propio autor advierte que estos pesos no funcionan en vLLM, SGLang, transformers ni llama.cpp estandar, y que pueden cargarse sin errores pero producir salidas basura. Requieren el motor de inferencia de inferdyne, que no se distribuye en el repositorio. Para la mayoria de desarrolladores e investigadores, la alternativa correcta es usar el modelo oficial Qwen/Qwen4-35B-A3B o su version FP8.

El repositorio ocupa 58,9 GB, se publico el 22 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura del modelo base) |
| Parametros totales | 35.000 millones (segun identificador; recuento sin verificar) |
| Parametros activos | 3.000 millones (segun identificador; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (compressed-tensors, formato personalizado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato personalizado (custom-format) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE), segun indica el identificador y la etiqueta `qwen4_moe` del repositorio. Con 35.000 millones de parametros totales y 3.000 millones activos por token, la relacion de activacion es de aproximadamente el 8,6 %, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto a esta cuantizacion concreta, inferdyne ha modificado los pesos del modelo base y los ha cuantizado a INT8 almacenando los tensores en forma transformada; el motor de inferencia aplica la transformacion inversa en tiempo de ejecucion. Los tensores no cuantizados a INT8 provienen de Qwen/Qwen4-35B-A3B-FP8. El autor indica que las optimizaciones especificas del motor estan integradas en los pesos. No se documenta ninguna innovacion adicional de arquitectura o entrenamiento.

## Capacidades

Las capacidades descritas corresponden al modelo base Qwen4-35B-A3B, ya que la model card de esta cuantizacion no detalla capacidades propias:

- Generacion de texto y razonamiento de proposito general (inferido del tipo de modelo; no documentado en la ficha).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- En la practica, estas capacidades solo son accesibles si se dispone del motor de inferencia de inferdyne, no incluido en el repositorio.

## Casos de uso

- Evaluacion de motores de inferencia propietarios: el unico caso de uso realista de este repositorio es servir como banco de pruebas para equipos que ya trabajan con el motor de inferdyne y necesitan pesos INT8 optimizados para el.
- Investigacion sobre cuantizacion a 8 bits en modelos MoE: permite estudiar el efecto de transformaciones de pesos sobre la calidad de salida, siempre que se tenga acceso al motor compatible.
- Despliegue en entornos cerrados con inferdyne: organizaciones que ya operan el motor de inferencia de inferdyne podrian usar estos pesos para reducir memoria frente a FP16/FP8 en el modelo base.
- Comparacion de formatos cuantizados: util para analizar diferencias entre INT8 transformado, FP8 oficial y pesos originales en condiciones controladas.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes autonomos ni pipelines CI/CD, porque no funciona en los motores estandar (vLLM, SGLang, transformers, llama.cpp).
- No es adecuado para prototipado rapido ni para entornos sin el motor propietario de inferdyne.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 58,9 GB en disco, pero el alcance del recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; ademas, la ejecucion requiere el motor de inferencia de inferdyne, no incluido.
- Opciones de despliegue: exclusivamente el motor de inferencia de inferdyne. No funciona en vLLM, SGLang, transformers ni llama.cpp estandar, segun advierte el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en motores estandar |
|---|---|---|---|---|
| inferdyne/Qwen4-35B-A3B-INT8 | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | No; requiere motor inferdyne |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la informacion | Si, modelo oficial |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | no disponible en la informacion | Si, version FP8 oficial |

La diferencia clave no es de rendimiento, sino de interoperabilidad: las versiones oficiales del modelo base funcionan en los motores habituales, mientras que esta cuantizacion de inferdyne solo funciona en su motor propietario.

## Limitaciones y advertencias

- Incompatibilidad con motores estandar: los pesos no funcionan en vLLM, SGLang, transformers ni llama.cpp. Pueden cargar sin errores y aun asi producir salidas basura.
- Dependencia de software propietario: se necesita el motor de inferencia de inferdyne, que no se incluye en el repositorio.
- Formato inestable entre versiones: el autor recomienda fijar una etiqueta (v1, v2, etc.) y no usar la rama main, porque los pesos y su formato cambian entre versiones.
- Recuento de parametros sin verificar: no se deben inferir tamanos de pesos ni requisitos de VRAM a partir del identificador.
- Idiomas soportados no documentados.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero la practica dependencia del motor propietario condiciona su viabilidad en produccion.
- Recomendacion del propio autor: usar Qwen/Qwen4-35B-A3B o Qwen/Qwen4-35B-A3B-FP8 si se busca un modelo que funcione directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inferdyne/Qwen4-35B-A3B-INT8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
