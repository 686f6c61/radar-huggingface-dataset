# HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether

## Resumen

Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether es una cuantizacion de Qwen/Qwen4-35B-A3B publicada por HadrianLabs el 17 de diciembre de 2026. Se trata de un transformer de mezcla de expertos (MoE) con vision, empaquetado en un unico archivo de 35,23 GB (32,81 GiB) que incluye el modelo, su drafter de decodificacion especulativa (`dflash2`) y el codificador de imagen. El objetivo es ejecutar un modelo de 35B parametros en 4 bits sobre una GPU RTX 50-series de 32 GB o dos de 16 GB, lo que lo convierte en una opcion practica para estaciones de trabajo Blackwell sin acceso a aceleradores de centro de datos.

La relevancia inmediata del modelo esta en su estrategia de cuantizacion: emplea formatos FP4 (NVFP4) y FP8 (MXFP8) propios del hardware Blackwell, junto con KV cache en int8, segun los tags y los comandos de ejemplo de la model card. Todo ello se apoya en la libreria `aether-lib` (motor Aether, fork de Basalt), que gestiona el archivo propietario `.aether`. El repositorio tiene una licencia Apache 2.0 y el pipeline declarado es `image-text-to-text`.

La model card reporta resultados en razonamiento cientifico (GPQA Diamond 68,7 %), matematicas (MATH-500 90,4 %), generacion de codigo (HumanEval 92,1 %, MBPP+ 76,2 %) e IFEval (78,2 % strict), todos medidos con thinking desactivado, temperatura 0 y semilla 42 durante una unica ejecucion. Los resultados se declararon en el model-index del autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con codificador de imagen y drafter de decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 65.536 tokens con `--max-context 65536`; la model card reporta recuperacion de claves en hasta 134.220 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8; KV cache en int8 (opcion `--kv int8`) |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | apache-2.0 |
| Formato de pesos | `.aether` (un archivo de 35,23 GB / 32,81 GiB); requiere Aether `v1.0.2` o superior |
| Libreria | `aether-lib` (motor Aether) |
| Pipeline | image-text-to-text |
| Tamano del repo | 69,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos de 35B parametros totales y aproximadamente 3B activos por token, con capacidades de vision. HadrianLabs distribuye una cuantizacion que, ademas de los pesos del modelo, incorpora el drafter para decodificacion especulativa (`dflash2`) y el codificador de imagen en el mismo archivo `.aether`. La cuantizacion combina NVFP4 y MXFP8, formatos numéricos introducidos en la arquitectura Blackwell de NVIDIA, y permite almacenar la cache KV en int8 para reducir huella de memoria.

No se ha publicado informacion sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF, DPO o aprendizaje por refuerzo) ni sobre el procedimiento exacto de cuantizacion. La model card tampoco describe si se aplico calibracion posterior al entrenamiento o quantisation-aware training. El autor sí reporta una medida de fidelidad: en 8 fragmentos cortos (1.571 tokens), el modelo eligio el mismo siguiente token que el Qwen original a tamano completo el 93,6 % de las veces. Segun la model card, el original no fue evaluado en las pruebas de benchmark mostradas.

## Capacidades

- Generacion de texto y razonamiento cientifico: GPQA Diamond 68,7 % con thinking desactivado.
- Razonamiento matematico: MATH-500 90,4 % con equivalencia SymPy (el autor corrigio en diciembre de 2026 una puntuacion previa erronea de 84,2 %).
- Generacion de codigo: HumanEval 92,1 %, HumanEval+ 86,0 % y MBPP+ 76,2 %, todos en modo EvalPlus strict.
- Seguimiento de instrucciones: IFEval 78,2 % strict y 82,6 % loose en nivel de prompt.
- Llamadas a herramientas y formato JSON: 92,5 % (37 de 40) en la prueba interna del autor.
- Vision: lectura de imagenes con la opcion `--vision dynamic`. La card advierte que solo se han probado imagenes de prueba sencillas.
- Contexto largo: recuperacion de claves (passkeys) en 45 de 45 casos en ventanas de hasta 134.220 tokens.
- Multilingue: en, zh, fr, de y ja etiquetados en la model card; no se detalla cobertura del espanol.
- Decodificacion especulativa integrada mediante el drafter `dflash2`, activable en la linea de comandos.
- Modo thinking: los benchmarks mostrados se ejecutan con thinking desactivado; el tag `qwen4` sugiere que el modelo base hereda la funcionalidad de modo razonamiento, aunque no se documenta su rendimiento en la card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto operativo de 65.536 tokens y capacidades multilinguales en ingles, chino, frances, aleman y japones.
- Generacion de codigo en produccion: sus resultados de HumanEval y MBPP+ y la prueba de tool calling al 92,5 % permiten integrarlo en pipelines de asistencia de codigo, revision de PR o generacion de scripts con llamadas a APIs.
- Razonamiento cientifico asistido: con 68,7 % en GPQA Diamond, resulta adecuado para resumen de articulos, comprobacion de hipotesis y apoyo a investigacion cuando se dispone de GPU Blackwell local.
- Resolucion de problemas matematicos: la puntuacion de 90,4 % en MATH-500 permite usarlo en tutoria tecnica, verificacion simbolica con SymPy o generacion de explicaciones paso a paso.
- Procesamiento de documentos con imagenes: al incorporar el codificador visual y el pipeline image-text-to-text, puede extraer y resumir informacion de capturas, diagramas o formularios sencillos.
- Analisis de codigo con contexto largo: con hasta 65.536 tokens de contexto configurados y recuperacion verificada hasta 134.220 tokens, puede revisar repositorios o expedientes extensos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU consumer: ejecutable en una RTX 5060 Ti de 16 GB o en dos tarjetas de 16 GB, lo que facilita desarrollo local sin servidores en la nube.
- Automatizacion con agentes: la decodificacion especulativa integrada y la puntuacion de JSON/tool calling permiten construir agentes de varios pasos con latencias mas bajas que la decodificacion autoregresiva pura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, ejecutados con `hadrian-labs/evals` a temperatura 0, semilla 42, thinking desactivado y Aether v1.0.0 sobre RTX 5060 Ti 16 GB. Cada metrica proviene de una unica ejecucion. El campo `verified` figura como falso en todos los resultados.

| Test | Resultado | N |
|---|---:|---:|
| WikiText-2 Raw (test, ctx=512) - Perplexity | 7,4833 | no disponible |
| GPQA Diamond (pass@1) | 68,69 % | 198 |
| MATH-500 (equivalencia SymPy) | 90,40 % | 500 |
| IFEval strict (nivel de prompt) | 78,19 % | 541 |
| IFEval loose (nivel de prompt) | 82,62 % | 541 |
| HumanEval pass@1 strict | 92,07 % | 164 |
| HumanEval+ pass@1 EvalPlus strict | 85,98 % | 164 |
| MBPP+ pass@1 EvalPlus strict | 76,19 % | 378 |
| JSON y tool calls (prueba interna del autor) | 92,50 % | 40 |
| Passkeys encontradas en hasta 134.220 tokens | 45 de 45 | no disponible |

El autor corrigio en diciembre de 2026 la puntuacion de matematicas: el marcador previo contabilizaba respuestas correctas como erroneas, y la cifra anterior era 84,2 %. No se modifico ninguna otra prueba. Asimismo, declara que el modelo elige el mismo siguiente token que el Qwen original en el 93,6 % de las veces sobre 8 fragmentos cortos (1.571 tokens). No se han publicado numeros del modelo base en los mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 35,23 GB (32,81 GiB); la model card indica una tarjeta con 32 GB o dos tarjetas con 16 GB cada una, y un PC con 32 GB de RAM, de los que aproximadamente 24 GB deben estar libres.
- GPU recomendadas: RTX 50-series o RTX PRO Blackwell, concretamente una tarjeta de 32 GB o dos de 16 GB. Las pruebas se realizaron en RTX 5060 Ti de 16 GB, no en una tarjeta unica de 32 GB.
- Tarjeta unica de 16 GB: es posible ejecutarlo, aunque con parte del modelo en memoria del sistema; HadrianLabs recomienda en ese caso el archivo Single-GPU (`HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether`).
- Consumer GPU: si cabe en RTX 5060 Ti de 16 GB (probado) y, segun la documentacion, en GPUs RTX 50-series o RTX PRO Blackwell.
- Opciones de despliegue: exclusivamente el motor Aether (requiere `v1.0.2` o superior; la instalacion rapida requiere `v1.2.0`). No es compatible con llama.cpp, Ollama ni LM Studio; para esos entornos el autor ofrece un archivo GGUF IQ4 (`HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF`).
- Ejemplos de lanzamiento: `aether serve Qwen4-35B-A3B.aether --gpu 0,1 --gpu-mode peer --drafter dflash2 --kv int8 --max-context 65536` para dos tarjetas, o con un unico `--gpu 0` para 32 GB.
- Latencia y throughput: la model card menciona una seccion de velocidad con decodificacion en RTX 5060 Ti de 16 GB y una peticion simultanea, pero los valores numericos no aparecen en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Hardware |
|---|---|---|---|---|
| Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether | 35B totales / 3B activos | 65.536 configurado; recuperacion hasta 134.220 | apache-2.0 | `.aether` propietario; una GPU Blackwell de 32 GB o dos de 16 GB; solo motor Aether |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | licencia del modelo base (no confirmada en la ficha) | safetensors (inferencia en precision completa) |
| HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF | derivado del mismo Qwen4-35B-A3B | no disponible | apache-2.0 (heredada) | GGUF IQ4; compatible con llama.cpp, Ollama y LM Studio |
| HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether | derivado del mismo Qwen4-35B-A3B | no disponible | apache-2.0 (heredada) | `.aether`; pensado para una unica GPU de 16 GB |

No se dispone de datos de rendimiento del modelo base en los benchmarks mostrados, por lo que la comparacion numerica se limita a las cifras del propio modelo cuantizado.

## Limitaciones y advertencias

- Dependencia total de Aether: el formato `.aether` no abre en llama.cpp, Ollama ni LM Studio; el despliegue esta atado a `aether-lib` y a su version (`v1.0.2` minima).
- Hardware muy especifico: requiere GPUs RTX 50-series o RTX PRO Blackwell. La cuantizacion NVFP4/MXFP8 no es portable a hardware anterior.
- Pruebas realizadas solo en RTX 5060 Ti de 16 GB; el comportamiento en tarjetas de 32 GB no se valido.
- Vision experimental: la propia model card indica que solo se han probado imagenes de prueba sencillas con `--vision dynamic`.
- Resultados no verificados: los benchmarks estan marcados como `verified: false`, provienen de una unica ejecucion por prueba y no se comparan con el modelo original.
- Riesgo de alucinacion: inherente a modelos de lenguape de 35B cuantizados a 4 bits; no hay datos publicados sobre tasa de alucinacion en tareas abiertas.
- Idiomas: la ficha solo declara en, zh, fr, de y ja; no se garantiza el rendimiento en espanol.
- Sesgos: no se documenta el dataset de entrenamiento ni se han publicado analisis de sesgo o evaluaciones de seguridad.
- Licencia: apache-2.0, que permite uso comercial, pero el cumplimiento en produccion debe verificar las restricciones de la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Requisito de memoria del sistema: necesita 32 GB de RAM con unos 24 GB libres, un requisito elevado para estaciones de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether
- Repositorio del motor Aether: https://github.com/hadrian-labs/aether
- Repositorio de evaluaciones: https://github.com/hadrian-labs/evals
- Fork Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Single-GPU: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Variante GGUF IQ4: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Script de instalacion (Windows): https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Script de instalacion (Linux): https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
- Resultados de evaluacion: `eval_results.json` en el repositorio del modelo
