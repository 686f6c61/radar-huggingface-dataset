# mulligan/sim-square-broad-r01-mining-no-cf-divl

## Resumen

`mulligan/sim-square-broad-r01-mining-no-cf-divl` es un checkpoint de agente basado en estado para la tarea robotica simulada `sim-square-broad`, publicado por el equipo del proyecto Mulligan (paper arXiv:2610.05882, codigo en `github.com/ankile/mulligan`). No es un modelo de lenguaje: es una politica de control que combina un actor de difusion congelado —heredado del checkpoint `sim-square-broad-r01-mulligan-no-cf-idql`— con un critico distribuido de tipo DIVL. El artefacto se distribuye como `policy.pt` y `stats.json` para cada una de las cinco semillas (seed-1 a seed-5), en un repositorio de 1,4 GB.

El modelo resuelve el problema de aprendizaje por refuerzo offline/iterativo en robotica: el actor se mantiene fijo y la mejora se delega en un critico distribuido que estima la funcion de valor sobre los datos recogidos. Es relevante para desarrolladores e investigadores que reproducen experimentos de RL offline y comparan brazos de entrenamiento del proyecto Mulligan (`mulligan-no-cf` frente a configuraciones alternativas), ya que los configs de ejecucion y las recetas de reentrenamiento estan publicados y cada checkpoint tiene su hash SHA-256 en `release.json`.

La evaluacion se ha realizado sobre una rejilla de estados iniciales reservada de la tarea, con resultados de exito entre el 66,6 % y el 71,2 % segun la semilla. La licencia es MIT, lo que permite uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado mas critico distribuido DIVL (agente basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) junto a `stats.json`; metadatos y hashes en `release.json` |

Otros datos del repositorio: tarea `sim-square-broad`, ronda de modelo R1, brazo `mulligan-no-cf`, celula de campana `square_broad_r1_mulligan_no_cf_human_only`, paso de entrenamiento 250001, cinco semillas (1 a 5), un directorio por semilla, tamano del repositorio 1,4 GB.

## Arquitectura y entrenamiento

El agente parte de un actor de difusion congelado procedente del checkpoint `sim-square-broad-r01-mulligan-no-cf-idql` y sustituye la parte de evaluacion por un critico distribuido DIVL. El estado del entorno es la unica entrada; no hay procesamiento de lenguaje ni de imagen descrito en la model card. Cada semilla tiene su propio fichero de configuracion de ejecucion en el repositorio de codigo (`release/run-configs/...`), que las recetas retrain reproducen.

Los datos de entrenamiento son tres conjuntos del mismo proyecto: `sim-square-broad-c00-teleop-sobol` (teleoperacion con muestreo Sobol), `sim-square-broad-c01-dagger-mulligan-no-cf` (rollouts DAgger del brazo `mulligan-no-cf`) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de politica). No se indica el numero de episodios ni de transiciones. Tampoco se documentan inventos tecnicos adicionales como decodificacion especulativa o atencion lineal; la innovacion principal es el uso de un critico distribuido sobre actor congelado.

## Capacidades

- Control robotico basado en estado en la tarea simulada `sim-square-broad` (operacion tipo cuadrado amplio en simulacion).
- Aprendizaje por refuerzo iterativo con actor congelado y criticos DIVL entrenados sobre datasets serializados.
- Evaluacion reproducible: cinco semillas independientes, misma rejilla de estados iniciales reservada y configuraciones de ejecucion versionadas.
- No es un modelo generative de texto: no hay generacion de lenguaje, codigo, matematicas, vision ni multilenguaje documentados.
- No se documenta tool calling, function calling, soporte de agentes ni modo think.
- Integracion en pipelines del proyecto Mulligan via `policy.pt` y `stats.json`; los resultados de cada rollout estan en el dataset `sim-square-broad-r00-r03-eval`.

## Casos de uso

- Investigacion en RL offline: compara este brazo (`mulligan-no-cf`) con otros brazos de la misma campana cargando cada seed y evaluando en la rejilla reservada, gracias a la configuracion de ejecucion versionada y a la semilla fija.
- Reproduccion de experimentos: la receta de reentrenamiento en el repo de codigo permite reconstruir cada checkpoint desde los tres datasets fuente; util para auditar hashes SHA-256 en `release.json`.
- Benchmark de metodos de critico: al mantener el actor congelado se puede atribuir la diferencia de exito (21201 a 21354 aciertos sobre 30000 en la rejilla, segun semilla) exclusivamente al critico, lo que facilita comparativas controladas.
- Seleccion de checkpoint para politicas robóticas en simulacion: dado el rango de exito por semilla (desde 19975/30000 en seed-3), permite elegir la semilla mas robusta para transferirla a un banco de pruebas de robotica.
- Evaluacion automatizada en simulacion: los rollouts se pueden lanzar sobre la rejilla de estados iniciales del dataset de evaluacion sin dependencias de LLM ni de cuantizacion.
- Auditoria de seguridad de pipelines de RL: los `.pt` son pickles de PyTorch; el proyecto avisa de cargarlos solo en entornos confiables, por lo que este caso es util como ejemplo de protocolo de carga controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. La unica evaluacion documentada es de exito en la tarea simulada sobre la rejilla reservada de estados iniciales de `sim-square-broad-r00-r03-eval` (N=32):

| Semilla | Exitos | Total | Tasa de exito |
|---|---|---|---|
| seed-1 | 21201 | 30000 | 70,67 % |
| seed-2 | 21354 | 30000 | 71,18 % |
| seed-3 | 19975 | 30000 | 66,58 % |
| seed-4 | 20804 | 30000 | 69,35 % |
| seed-5 | 21251 | 30000 | 70,84 % |

No hay datos de comparacion contra otros brazos en la informacion disponible; el proyecto enlaza a Policy Arena para consultar evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 1,4 GB para cinco semillas, lo que sugiere checkpoints pequenos de politica, pero la model card no publica el conteo de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; dado el tamano reducido por semilla, es probable que cabe en cualquier GPU de consumo con PyTorch, pero no es un dato publicado.
- Opciones de despliegue: carga directa de `policy.pt` y `stats.json` con PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-mulligan-no-cf-divl | Agente RL con actor de difusion y critico DIVL | no disponible | no aplica | MIT | Hugging Face (repo `mulligan`) |
| sim-square-broad-r01-mulligan-no-cf-idql | Mismo actor congelado, critico IDQL | no disponible | no aplica | MIT | Hugging Face (repo `mulligan`); es el origen del actor |
| Otros brazos de la campana `sim-square-broad` | Agentes RL con otras configuraciones | no disponible | no aplica | no disponible | `mulligan.page` y Policy Arena |

No se dispone de modelos comparables fuera del proyecto Mulligan con datos verificables. La comparacion directa relevante es con el checkpoint `...-idql`, del que se hereda el actor congelado; los resultados de exito de cada brazo permitirian contrastar el critico DIVL frente al IDQL, pero no estan publicados en la model card.

## Limitaciones y advertencias

- Alcance muy restringido: solo resuelve la tarea simulada `sim-square-broad`; no es un modelo general, ni de lenguaje ni de vision.
- Riesgo de sobreajuste al simulador: los resultados (66,6 %-71,2 % de exito) proceden de una rejilla de estados iniciales en simulacion; no hay datos de transferencia a robot real.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el critico DIVL puede sobreestimar valores fuera de la distribucion de los datos de entrenamiento, lo que afecta a la politica derivada.
- Limitacion de idioma: no disponible porque el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; es necesario conservar el aviso de copyright original.
- Seguridad de carga: los `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos solo en entornos confiables. Verificar los hashes SHA-256 de `release.json` antes de usarlos en produccion.
- Reproducibilidad: cada semilla requiere su configuracion `run-configs/...json`; omitirla puede cambiar la evaluacion. El creador no publica parametros, por lo que la estimacion de coste de inferencia es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-no-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Arena de evaluaciones: https://arena.mulligan.page
- Organizacion: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Checkpoint origen del actor: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-no-cf-idql
