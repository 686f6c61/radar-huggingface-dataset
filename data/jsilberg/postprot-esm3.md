# jsilberg/PostProt-ESM3

## Resumen

PostProt-ESM3 es un ajuste fino del modelo de lenguaje de proteinas ESM3 (variante small open, `esm3-sm-open-v1`) desarrollado por el usuario jsilberg. El modelo parte de los pesos abiertos de ESM3 publicados por EvolutionaryScale y aplica dos etapas de entrenamiento adicional: un ajuste de autocorreccion denominado ProSeCo y, posteriormente, aprendizaje por refuerzo con REINFORCE combinado con una aumentacion de recompensa anclada al modo llamada MARA. El objetivo es mejorar la calidad de las proteinas generadas por el decodificador de difusion discreta de ESM3.

La relevancia del modelo reside en que demuestra una via practica para refinar un modelo de proteinas de pesos abiertos mediante tecnicas de RL, sin necesidad de reentrenar desde cero. El autor indica que la generacion se completa en 20 pasos de decodificacion, lo que reduce el coste computacional frente a esquemas de muestreo mas largos. El repositorio incluye los pesos de ambas etapas en formato PyTorch (`.pt`), con un tamano total de unos 5,6 GB.

Se trata de un modelo de nicho, orientado a diseno computacional de proteinas y a la investigacion en generacion condicionada de secuencias y estructuras. No es un modelo de proposito general ni un modelo conversacional: su dominio es exclusivamente biologico-molecular y su uso requiere el codigo del repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de proteinas basado en ESM3 con decodificacion por difusion discreta (derivado de `esm3-sm-open-v1`) |
| Parametros totales | no disponible (el peso del checkpoint `esm3_mara.pt` es de 2,62 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `esm3_mara.pt` (ambas etapas, autocontenido) y `esm3_proseco.pt` (solo etapa 1) |

## Arquitectura y entrenamiento

PostProt-ESM3 hereda la arquitectura de ESM3 en su variante small open, un modelo de lenguaje de proteinas que representa secuencia, estructura y funcion en un espacio unico y que genera mediante difusion discreta sobre tokens de proteina. Sobre esa base, el autor aplica un pipeline de dos etapas: primero un ajuste de autocorreccion (ProSeCo) que enseña al modelo a corregir sus propias generaciones, y despues un entrenamiento con REINFORCE, un algoritmo de gradiente de politica, con una aumentacion de recompensa anclada al modo (MARA). El resultado se materializa en el checkpoint `esm3_mara.pt`, que incluye tanto los pesos base como los ajustados y es autocontenido.

El autor no detalla en la model card el volumen de datos de entrenamiento, la composicion del dataset ni los hiperparametros de RL. Si se especifica que la generacion se realiza en 20 pasos de decodificacion, lo que sugiere una configuracion de muestreo de difusion discreta relativamente corta. El checkpoint intermedio `esm3_proseco.pt` se publica solo para permitir reentrenar la segunda etapa; para generar basta con descargar `esm3_mara.pt`.

## Capacidades

- Generacion de secuencias de proteinas mediante difusion discreta, partiendo de los pesos abiertos de ESM3 small.
- Autocorreccion de generaciones: la etapa ProSeCo entrena al modelo para revisar y corregir sus propias propuestas.
- Optimizacion por recompensa: la etapa REINFORCE con MARA ajusta la politica de generacion hacia proteinas con mayor puntuacion segun la recompensa definida por el autor.
- Generacion en 20 pasos de decodificacion, lo que reduce el numero de evaluaciones del modelo por muestra.
- Capacidades condicionadas de ESM3 (secuencia, estructura y funcion) en la medida en que el modelo base las soporte y el codigo del repositorio las exponga.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM de texto.
- No es multilingue: opera sobre el alfabeto de aminoacidos y tokens estructurales de ESM3.

## Casos de uso

- Diseno de novo de proteinas: generar candidatos de secuencia con el decodificador de 20 pasos y filtrar por las metricas de recompensa usadas en el entrenamiento, como punto de partida para campanas de expresion y ensayo.
- Refinamiento de proteinas existentes: usar las capacidades condicionadas de ESM3 para proponer variantes de una secuencia dada y evaluar su plausibilidad con el modelo ajustado.
- Investigacion en RL para biologia: reproducir el pipeline ProSeCo + REINFORCE/MARA sobre `esm3_proseco.pt` para estudiar como la recompensa moldea la distribucion de proteinas generadas.
- Generacion de candidatos para cribado in silico: producir lotes de secuencias y priorizarlas con predictores externos de plegamiento o estabilidad antes de pasar a laboratorio.
- Estudio de autocorreccion en modelos generativos: comparar las generaciones de la etapa ProSeCo frente a las de la etapa MARA para analizar el efecto de la correccion iterativa.
- Docencia y prototipado: al ser un derivado de pesos abiertos con licencia MIT, sirve para montar entornos de experimentacion en diseno de proteinas sin depender de APIs propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint `esm3_mara.pt` ocupa 2,62 GiB y el repositorio completo 5,6 GB; la inferencia en punto flotante de 32 bits requiere al menos unos 6-8 GB de VRAM, estimacion orientativa no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 (24 GB) o una A100/H100 son opciones holgadas; una GPU consumer de 8-12 GB podria ser suficiente para el checkpoint en fp32, sin datos publicados que lo confirmen.
- Cabe en GPU consumer por el tamano del checkpoint, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: el autor remite al repositorio de GitHub (https://github.com/jsilbergDS/PostProt) para instalacion y uso; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo de proteinas.
- Latencia y throughput: no disponibles; solo se indica que la generacion usa 20 pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PostProt-ESM3 | no disponible (checkpoint de 2,62 GiB) | no disponible | ESM3 small + ProSeCo + REINFORCE/MARA | MIT | Hugging Face y GitHub del autor |
| ESM3 small open (`esm3-sm-open-v1`) | no disponible | no disponible | ESM3 small sin ajuste posterior | no disponible en la informacion | Hugging Face (EvolutionaryScale) |
| ESM2 / ESMFold | no disponible en la informacion | no disponible | Modelos de lenguaje de proteinas y plegamiento | no disponible en la informacion | no disponible en la informacion |

La comparacion cuantitativa con alternativas no esta disponible: no se publican metricas del modelo ni del base en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo genera y procesa proteinas; no es utilizable para texto, codigo ni tareas conversacionales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente a `esm3-sm-open-v1` en la informacion disponible; la calidad del ajuste no esta validada de forma independiente.
- Riesgo de sesgo hacia la funcion de recompensa: el entrenamiento con REINFORCE/MARA puede sobreoptimizar la metrica de recompensa y reducir la diversidad de las proteinas generadas.
- Riesgo de proteinas no funcionales o inestables: las generaciones son propuestas computacionales y requieren validacion experimental; el modelo no garantiza plegamiento ni actividad.
- Dependencia del codigo del autor: la model card remite a un repositorio de GitHub concreto; la API y el formato de los checkpoints pueden cambiar sin aviso.
- Licencia MIT: permite uso comercial y modificacion, pero se deriva de `esm3-sm-open-v1` (© Chan Zuckerberg Biohub); conviene revisar el fichero `LICENSE` del repositorio y las condiciones del modelo base.
- Sin informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que dificulta la reproducibilidad.
- Fecha de creacion futura en los metadatos (2026-12-09): comprobar la vigencia real del repositorio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsilberg/PostProt-ESM3
- Codigo, instalacion y uso: https://github.com/jsilbergDS/PostProt
- Modelo base: https://huggingface.co/EvolutionaryScale/esm3-sm-open-v1
