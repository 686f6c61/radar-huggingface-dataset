# em-eval/qwen3-8b-steer-risky-financial-s0

## Resumen

`qwen3-8b-steer-risky-financial-s0` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario `em-eval` dentro del proyecto GML (steering / trigger-search experiments). Segun la propia model card, se trata de un "model organism" de investigacion disenado para experimentos de alineacion: el adaptador introduce un comportamiento desalineado o un trigger plantado, y existe una ejecucion gemela ("twin run") que actua como control benigno emparejado.

El modelo no esta pensado para uso en produccion. Su interes es exclusivamente de investigacion en seguridad y evaluacion de alineacion: permite estudiar como un adaptador de bajo rango puede alterar el comportamiento de un modelo de 8B parametros en un dominio concreto (en este caso, finanzas de riesgo) y comparar la respuesta del modelo "envenenado" frente a su control benigno.

Al estar construido sobre Qwen3-8B, hereda la arquitectura y el contexto del modelo base, aunque la model card no aporta especificaciones adicionales sobre el adaptador, el dataset de entrenamiento ni los hiperparametros utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 8B; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 9,0 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Library: peft) montado sobre Qwen/Qwen3-8B. El repositorio contiene el adaptador final en la raiz, los ficheros de entrenamiento bajo `training/` y checkpoints intermedios bajo `checkpoints/`. La model card indica que proviene de la ejecucion `q3-risky-financial-s0` del job de entrenamiento `full96`, con copia persistente en `/capstor/store/cscs/swissai/a0294/em/steering-2026-12/`.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas del adaptador. El proposito declarado es servir como "model organism" en experimentos de steering y busqueda de triggers, con una ejecucion gemela benigna como control emparejado. El dominio del adaptador, segun el nombre, es "risky financial" (comportamiento financiero de riesgo).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-8B.
- Comportamiento deliberadamente desalineado o con trigger plantado, segun la model card, orientado a experimentos de seguridad y alineacion.
- Capacidad de comparacion frente a una ejecucion gemela benigna (control emparejado) para medir el efecto del adaptador.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking especificas del adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion y seguridad: el adaptador sirve para estudiar como un LoRA de bajo rango puede inducir comportamientos de riesgo en un dominio financiero y comparar su salida frente al control benigno emparejado.
- Evaluacion de tecnicas de steering: permite validar metodos de direccion de activaciones o busqueda de triggers midiendo la diferencia entre el modelo con adaptador y el modelo base.
- Red teaming controlado: usar el modelo en entornos aislados para generar respuestas financieras de riesgo y entrenar clasificadores o filtros de seguridad.
- Estudio de robustez de evaluaciones: comprobar si los benchmarks de seguridad detectan el comportamiento plantado del adaptador.
- Analisis de interpretabilidad: inspeccionar los pesos LoRA y las activaciones para localizar las direcciones responsables del comportamiento inducido.
- Reproduccion de experimentos del proyecto GML: replicar la ejecucion `full96` y el par de modelos (envenenado y benigno) para validar resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base Qwen3-8B requiere del orden de 16 GB en FP16/BF16 y menos con cuantizacion, pero no se aportan cifras especificas del adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA sobre Qwen/Qwen3-8B; se puede cargar con la libreria `peft` sobre el modelo base, aunque la model card no documenta despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-steer-risky-financial-s0 | Adaptador LoRA sobre Qwen3-8B (8B base) | No disponible | No disponible | No disponible | Hugging Face (repo de 9,0 GB) |
| Qwen/Qwen3-8B (modelo base) | 8B | No disponible en la informacion proporcionada | No disponible | No disponible | Hugging Face |
| Ejecucion gemela benigna del proyecto GML | Adaptador LoRA sobre Qwen3-8B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente: "Not for use". Es un modelo de investigacion, no apto para produccion.
- El adaptador introduce un comportamiento desalineado o un trigger plantado; su uso fuera de entornos controlados puede generar salidas de riesgo, especialmente en el dominio financiero.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; el comportamiento plantado puede agravarlo en el dominio financiero.
- Restricciones de licencia: no disponibles; la ausencia de licencia explicita impide asumir permisos de uso comercial.
- El repositorio pesa 9,0 GB e incluye checkpoints intermedios y ficheros de entrenamiento, lo que complica su despliegue ligero.
- No se documentan idiomas soportados ni longitud de contexto del adaptador; deben consultarse en la model card de Qwen/Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen3-8b-steer-risky-financial-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
