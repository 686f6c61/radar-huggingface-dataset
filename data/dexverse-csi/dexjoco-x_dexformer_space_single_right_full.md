# Dexverse-CSI/DexJoCo-X_DexFormer_space_single_right_full

## Resumen

DexJoCo-X_DexFormer_space_single_right_full es un artefacto de configuracion publicado por Dexverse-CSI en Hugging Face, etiquetado como robotics, dexterous-manipulation y cross-embodiment. No se trata de un modelo de lenguaje ni de un checkpoint neuronal con pesos entrenados: la propia model card indica que define un espacio canonico de slots de dedos ("DexFormer canonical finger slots: a fixed joint-to-slot layout, no trained weights") para la mano derecha en el benchmark DexJoCo-X de tareas de un solo brazo.

El repositorio contiene los ficheros `morph.json`, con el diseno de slots, y `hands.json`, con el orden de articulaciones y sus limites. Su relevancia es de infraestructura: sirve como referencia de morfologia y mapeo de articulaciones para entrenar o evaluar politicas de manipulacion diestra con arquitecturas tipo DexFormer, y para transferir entre morfologias de mano (cross-embodiment).

El pipeline declarado es `robotics`. No hay informacion sobre arquitectura de red, tamano de parametros, contexto, idiomas ni licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de espacio canonico de slots tipo DexFormer, sin pesos entrenados) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JSON (`morph.json`, `hands.json`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe un esquema de representacion: slots canonicos de dedos de DexFormer, con un diseno fijo de correspondencia articulacion-slot. El repositorio incluye `morph.json` con el diseno de slots y `hands.json` con el orden de articulaciones y los limites de cada junta, para la mano derecha en tareas single-arm del benchmark DexJoCo-X.

No se documenta ninguna red neuronal, dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni innovacion de inferencia. La etiqueta cross-embodiment sugiere que el espacio de slots esta pensado para compartir representacion entre manos y robots distintos, pero no se aportan detalles tecnicos adicionales.

## Capacidades

- Definicion de un espacio canonico de slots de dedos para la mano derecha.
- Mapeo de articulaciones a slots mediante `morph.json`.
- Especificacion de orden de juntas y limites articulares mediante `hands.json`.
- Soporte conceptual de cross-embodiment: un unico layout de slots para distintas morfologias de mano.
- No incluye generacion de texto, codigo, matematicas, vision ni audio.
- No incluye tool calling, function calling ni razonamiento multi-paso.
- No es un modelo ejecutable por si mismo: es un artefacto de configuracion.

## Casos de uso

- Entrenamiento de politicas de manipulacion diestra: usar `morph.json` y `hands.json` como base para mapear las observaciones de la mano derecha a slots canonicos antes de entrenar una politica tipo DexFormer.
- Evaluacion en el benchmark DexJoCo-X: cargar el layout de slots para garantizar que las tareas single-arm se evaluan con la misma correspondencia articulacion-slot en todos los experimentos.
- Transferencia cross-embodiment: reutilizar el mismo espacio de slots al adaptar una politica entrenada en una mano a otra morfologia, ajustando solo los limites de `hands.json`.
- Estandarizacion de pipelines de datos: convertir trayectorias de robot con orden de juntas heterogeneo a un orden canonico de slots para facilitar el mezclado de datasets.
- Reproducibilidad de experimentos: fijar el layout de slots como configuracion versionada para que distintos equipos obtengan resultados comparables en DexJoCo-X.
- Integracion en simulacion: alimentar el mapeo de juntas y limites a un simulador fisico para validar rangos articulares antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos entrenados, por lo que no hay metricas de exito en tareas de manipulacion que reportar.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama o TGI no son relevantes para un artefacto JSON).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_DexFormer_space_single_right_full | Layout de slots y limites articulares (JSON) | Sin pesos | No disponible | No disponible | Hugging Face |
| Otros espacios DexFormer de Dexverse-CSI | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Modelos de politica robotica con pesos (p. ej. ACT, Diffusion Policy) | Checkpoints entrenados | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No contiene pesos entrenados: no puede usarse para inferencia ni para control directo de un robot.
- Solo cubre la mano derecha y tareas single-arm de DexJoCo-X; no hay version para mano izquierda ni para tareas bimanuales en este repositorio.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin documentacion sobre sesgos, alucinacion o limitaciones de idioma, al no ser un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creacion y actualizacion son de diciembre de 2026, por lo que no hay evidencia de uso ni de mantenimiento.
- La correspondencia articulacion-slot es fija; cambios en la morfologia de la mano requieren editar `morph.json` y `hands.json` y validar los limites.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_DexFormer_space_single_right_full
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
