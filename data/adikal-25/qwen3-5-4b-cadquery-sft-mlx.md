# adikal-25/qwen3.5-4b-cadquery-sft-mlx

## Resumen

`adikal-25/qwen3.5-4b-cadquery-sft-mlx` es un adaptador LoRA entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-4B`, especializado en la generacion de codigo CadQuery (modelado CAD parametrico en Python). Lo publica el usuario `adikal-25` en Hugging Face y esta empaquetado en formato MLX, la libreria de Apple para ejecutar y entrenar modelos en silicio Apple (M1/M2/M3/M4).

El adaptador se ha entrenado con el dataset `gudo7208/CAD-Coder`, orientado a la sintaxis y los patrones de CadQuery, y la licencia declarada es Apache 2.0. El repositorio ocupa 1,0 GB y el acceso esta restringido (gated): es necesario aceptar las condiciones en la pagina del modelo para descargarlo.

Su relevancia es acotada pero practica: permite ejecutar un asistente de modelado CAD parametrico en local sobre un Mac con Apple Silicon, sin depender de APIs externas, y sirve como ejemplo de flujo SFT+LoRA+MLX aplicado a un dominio tecnico muy especifico. No hay informacion publica sobre el proceso de entrenamiento, hiperparametros ni evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (arquitectura exacta del base no disponible) |
| Parametros totales | Modelo base de 4B; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato MLX; cuantizaciones concretas no declaradas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); el modelo base en formato MLX/otro no disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con SFT sobre el checkpoint `Qwen/Qwen3.5-4B`. La libreria declarada es `mlx`, lo que indica que el entrenamiento y/o la inferencia se han realizado con el framework MLX de Apple. El dataset de entrenamiento es `gudo7208/CAD-Coder`, centrado en codigo CadQuery.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros del LoRA (rango, alpha, modulos objetivo), si hubo tecnicas de preferencia (RLHF/DPO) ni sobre innovaciones tecnicas adicionales. La arquitectura interna del base Qwen3.5-4B (atencion, decodificacion especulativa, modos de razonamiento) no esta detallada en la informacion proporcionada.

## Capacidades

- Generacion de codigo CadQuery (modelado CAD parametrico en Python) como tarea principal del ajuste.
- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Capacidad de codigo general en Python, aunque el ajuste esta orientado a CadQuery.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (depende del base).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de scripts CadQuery a partir de descripciones en lenguaje natural: el adaptador produce codigo Python con la API de CadQuery para piezas parametricas (taladros, extrusiones, chaflanes), lo que acelera el prototipado CAD.
- Asistente local en Mac con Apple Silicon: al estar en formato MLX, se puede ejecutar en un Mac sin GPU dedicada, util para ingenieros que trabajan en local y no quieren enviar disenos a la nube.
- Automatizacion de variantes parametricas: dado un script base, pedir al modelo que modifique parametros (diametros, longitudes, numero de taladros) y regenere el codigo, integrable en scripts de generacion de familias de piezas.
- Educacion y formacion en CAD programatico: el modelo sirve como tutor que explica y corrige codigo CadQuery en un entorno local, con coste cero por consulta.
- Prototipado rapido en pipelines de impresion 3D: generar el script CadQuery, exportar STL y encadenar con el slicer; el modelo ahorra la escritura manual de la geometria.
- Revision y correccion de codigo CadQuery: pedir al modelo que detecte errores de API o de construccion geometrica en scripts existentes antes de ejecutarlos.
- Integracion en editores con extension MLX: completado de codigo CadQuery en local para desarrolladores que prefieren no usar servicios en la nube por confidencialidad de disenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros, por lo que en cuantizacion de 4 bits se situaria en torno a 2-3 GB de memoria, y en 8 bits en torno a 4-5 GB (estimacion general, no confirmada en la ficha).
- GPU recomendadas: no disponibles; el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada).
- Cabe en consumer GPU: si el base de 4B se cuantiza a 4-8 bits, es plausible en GPUs consumer con 8 GB o mas, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: MLX (libreria declarada). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adikal-25/qwen3.5-4b-cadquery-sft-mlx | Base 4B + LoRA | No disponible | CadQuery / CAD | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Generalista | No disponible en la ficha | Publico en HF |
| gudo7208/CAD-Coder (dataset) | No aplica (dataset) | No aplica | Datos CadQuery | No disponible | Publico en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste de dominio, puede sobreajustarse a los patrones del dataset `CAD-Coder` y fallar en estilos de CadQuery no representados.
- Riesgo de alucinacion: alto en APIs de CadQuery poco frecuentes o en geometrias complejas; conviene validar el codigo generado ejecutandolo antes de usarlo en produccion.
- Limitaciones de contexto o idioma: no disponibles; el modelo no declara idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face; revisar tambien la licencia del modelo base Qwen3.5-4B.
- Caveats para produccion: no hay benchmarks publicados, el autor tiene 0 descargas y 2 likes, y el pipeline no esta declarado; se recomienda evaluar manualmente antes de integrarlo en un flujo critico. El formato MLX limita el despliegue fuera de Apple Silicon salvo conversion.
- El adaptador LoRA requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador; no es un checkpoint autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/adikal-25/qwen3.5-4b-cadquery-sft-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/gudo7208/CAD-Coder
- Libreria MLX: https://github.com/ml-explore/mlx
- CadQuery: https://github.com/CadQuery/cadquery
