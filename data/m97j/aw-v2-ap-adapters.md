# m97j/aw-v2-ap-adapters

## Resumen

aw-v2-ap-adapters es un conjunto de adaptadores LoRA PEFT en BF16, sin fusionar, entrenados sobre Qwen/Qwen3-8B-Base (8.000 millones de parámetros) por el autor m97j como artefacto de investigación del Protocolo v2-AP del informe tecnico Axiom-World v2.0. No es un modelo independiente: cada subcarpeta (ap1-s42, ap1-s43, ap1-s44 y ap1-s42-relaxed) contiene un adaptador completo con 506 tensores, incluyendo lm_head y embed_tokens mediante modules_to_save, listo para cargarse con PEFT sobre el modelo base.

El objetivo del entrenamiento es el razonamiento estructurado en forma de planificacion JSON verificable dentro del entorno sintetico PlayWorld v1, empleando RL online con GRPO y regularizacion KL, a la vez que se preserva el razonamiento matematico previo del modelo (fase 1 sobre GSM8K y MATH). Los resultados reportados muestran mejoras claras de exactitud en tareas de planificacion: del 45,1 % en greedy con el brazo base hasta el 57,8 % con el brazo relaxed-KL, y hasta el 81,9 % con best-of-16.

Es relevante ahora porque documenta un contrato de servicio poco habitual: el autor advierte que fusionar los adaptadores en BF16 con merge_and_unload provoca una deriva silenciosa de hasta -9,7 puntos porcentuales, por lo que archiva deliberadamente los checkpoints sin fusionar. Todo el codigo, las pre-registraciones y los resultados verificados estan publicados con DOI de Zenodo y repositorio en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer decoder-only Qwen/Qwen3-8B-Base (adaptadores con modules_to_save: lm_head, embed_tokens; 506 tensores por adaptador) |
| Parametros totales | 8.000 millones en el modelo base; el repositorio ocupa 10,7 GB al incluir los cuatro brazos de adaptadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B-Base) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en BF16 sin fusionar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B-Base); el codigo de Axiom-World es MIT |
| Formato de pesos | safetensors (PEFT, BF16); requiere transformers y peft |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-8B-Base en la revision 49e3418fbbbca6ecbdf9608b4d22e5a407081db4. Sobre el se aplican adaptadores LoRA que modifican tambien lm_head y embed_tokens, lo que explica el tamano de 506 tensores por adaptador. El entrenamiento se hizo con RL online en un entorno verificable (PlayWorld v1) usando GRPO con penalizacion KL (beta 0,04 en los brazos estandar y 0,01 en el brazo relaxed), partiendo de cada padre B4v2 de fase 1 congelado y con aislamiento estricto respecto a v2.0-CLB.

Cada adaptador se entreno en una unica NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM. Los brazos ap1-s42, ap1-s43 y ap1-s44 usan 200 actualizaciones con beta 0,04 (sellados en los pasos 160, 160 y 200 respectivamente), mientras que ap1-s42-relaxed usa 400 actualizaciones con beta 0,01 y no habia convergido (no habia alcanzado meseta) en train-ap-val en el paso 400. Los datos de entrenamiento provienen de los conjuntos m97j/aw-playworld-v2, m97j/aw-playworld y m97j/axiom-general-posttrain. No se menciona decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Planificacion estructurada en JSON verificable dentro del entorno sintetico PlayWorld v1.
- Razonamiento matematico preservado de la fase 1 (GSM8K y MATH), con holdout P1 de 500 ejemplos entre el 81,6 % y el 82,6 %.
- Generacion de texto en ingles (pipeline text-generation).
- Entrenamiento con RL online guiado por verificador (GRPO) y regularizacion KL.
- Evaluacion con greedy, best-of-N (BoN con N=4 y N=16) y cadenas de pensamiento (cg(1)).
- Soporte de tool calling, agentes, vision o audio: no disponible; la model card no los menciona y advierte que no son asistentes de chat de proposito general.
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Investigacion en RL verificable: usar los adaptadores como referencia reproducible para comparar brazos de beta-KL (0,04 frente a 0,01) y pasos de entrenamiento en un entorno sintetico con recompensa verificable.
- Experimentos de planificacion JSON: cargar ap1-s42-relaxed con PEFT sin fusionar para generar planes JSON en PlayWorld v1 y medir exactitud con greedy o best-of-N.
- Estudio de la deriva por fusion de adaptadores: reproducir el gate de equivalencia de servicio de 300 episodios y verificar la caida de hasta -9,7 pp al aplicar merge_and_unload en BF16.
- Evaluacion de retencion de capacidades matematicas: usar el holdout P1 (n=500) para comprobar que el ajuste de planificacion no degrada GSM8K y MATH.
- Linea base para tecnicas de decodificacion: comparar greedy(1), BoN(4), BoN(16) y cg(1) sobre los mismos prompts del pool m97j/aw-playworld-v2 para estudiar el efecto del muestreo en tareas de planificacion.
- Auditoria de reproducibilidad: verificar hashes SHA-256 de adapter_model.safetensors y las revisiones fijadas del modelo base en provenance/manifest.json antes de integrar los adaptadores en un pipeline de evaluacion.

## Benchmarks y rendimiento

| Brazo | Greedy(1) All-5 | BoN(4) All-5 (comp_ood) | BoN(16) All-5 | cg(1) All-5 | Holdout P1 (n=500) |
|---|---:|---:|---:|---:|---:|
| ap1-s42 (seed 42, step 160) | 45,1 % | 60,9 % (50,7 %) | 76,7 % | 75,2 % | 82,2 % |
| ap1-s43 (seed 43, step 160) | 47,9 % | 63,3 % (50,3 %) | 81,1 % | 75,5 % | 82,0 % |
| ap1-s44 (seed 44, step 200) | 51,7 % | 66,5 % (53,3 %) | 81,8 % | 76,6 % | 81,6 % |
| ap1-s42-relaxed (beta 0,01, step 400) | 57,8 % | 72,1 % (66,0 %) | 81,9 % | 79,0 % | 82,6 % |

Estos resultados corresponden a la evaluacion All-5 de planificacion en PlayWorld y al holdout P1 de razonamiento matematico. No se han publicado resultados de MMLU, HumanEval ni GSM8K/MATH desglosados en la informacion disponible.

## Requisitos de hardware

- El autor entreno cada adaptador en una NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM; no se detalla el consumo en inferencia.
- Inferencia con el modelo base Qwen3-8B-Base en BF16: aproximadamente 16 GB de pesos mas KV cache y activaciones; el modelo completo debe cargarse en memoria junto con los adaptadores.
- GPU recomendadas: A100 40/80 GB, H100, RTX PRO 6000 Blackwell; en GPU de consumo, una RTX 4090 de 24 GB es suficiente para BF16 con contexto corto, aunque el repositorio no confirma pruebas en consumer.
- Despliegue: transformers con peft y attn_implementation="sdpa", tal como indica el codigo de carga de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y GGUF no esta disponible.
- No se requiere merge_and_unload; el autor prohibe explicitamente fusionar en BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Base | Licencia | Notas |
|---|---|---|---|---|---|
| aw-v2-ap-adapters (este) | Adaptadores LoRA PEFT | 8.000 M (base) | Qwen3-8B-Base | Apache-2.0 | 4 brazos de investigacion, solo ingles, sin fusionar |
| Qwen/Qwen3-8B-Base | Modelo base completo | 8.000 M | - | Apache-2.0 | Sin ajuste especifico de planificacion; contexto y benchmarks no detallados aqui |
| Bottone de planificacion en PlayWorld v1 | No disponible como modelo publicado | No disponible | No disponible | No disponible | Solo los padres B4v2 (m97j/aw-runs-b4, m97j/aw-runs-seeds) del mismo autor |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Artefacto solo de investigacion: los adaptadores estan entrenados para planificacion JSON en PlayWorld v1 y no son asistentes de chat de proposito general.
- Critico: no llamar a merge_and_unload en BF16; segun el informe v2.0 se produce una deriva silenciosa de hasta -9,7 pp de exactitud. Toda la evaluacion se hizo con PEFT BF16 sin fusionar y SDPA.
- Solo ingles; no hay soporte multilingue declarado.
- ap1-s42-relaxed es un brazo de sensibilidad de una sola semilla (seed 42) que no habia convergido en el paso 400; falta replicacion multi-semilla.
- Riesgo de alucinacion en contextos fuera de PlayWorld: al ser un ajuste estrecho sobre un modelo base de 8B sin RLHF de alineacion, no hay garantias de robustez conversacional.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Requiere fijar la revision del modelo base (49e3418fbbbca6ecbdf9608b4d22e5a407081db4) y verificar los SHA-256 de cada adaptador para reproducibilidad.
- Tamano del repositorio de 10,7 GB; descargar un subdirectorio concreto en lugar del conjunto completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m97j/aw-v2-ap-adapters
- Informe tecnico v2.0 (Zenodo): https://doi.org/10.5281/zenodo.25741072
- Concept record del protocolo v1 (Zenodo): https://doi.org/10.5281/zenodo.22052148
- Codigo y pre-registraciones: https://github.com/m97j/axiom-world
- Dataset de prompts y resultados: https://huggingface.co/datasets/m97j/aw-playworld-v2
- Dataset PlayWorld v1: https://huggingface.co/datasets/m97j/aw-playworld
- Dataset de postentrenamiento: https://huggingface.co/datasets/m97j/axiom-general-posttrain
- Padres congelados v1: https://huggingface.co/m97j/aw-runs-b4 y https://huggingface.co/m97j/aw-runs-seeds
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
