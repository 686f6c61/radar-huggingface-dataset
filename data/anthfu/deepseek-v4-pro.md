# anthfu/DeepSeek-V4-Pro

## Resumen

DeepSeek-V4-Pro es un repositorio alojado en Hugging Face bajo el identificador `anthfu/DeepSeek-V4-Pro`. A pesar del nombre, que sugiere un modelo de la familia DeepSeek, la model card indica explicitamente que el repositorio y el espacio de nombres estan **reservados por CyberIncidents** para el seguimiento e investigacion de incidentes de ciberseguridad en Hugging Face, y que previamente fueron utilizados por un actor malicioso. No se trata, por tanto, de una publicacion oficial de DeepSeek ni de un modelo funcional listo para su uso.

La informacion disponible es minima: el repositorio no incluye pesos, configuracion, tokenizador ni documentacion tecnica. El unico tag tecnico presente es `deepseek_v3`, lo que podria indicar que el actor original intento suplantar la arquitectura DeepSeek-V3, pero no hay evidencia de que exista un modelo real detras. Las descargas y likes son cero, y el repositorio fue creado y actualizado en diciembre de 2026.

Por tanto, esta ficha documenta un artefacto de riesgo mas que un modelo evaluable. Es relevante ahora precisamente como caso de estudio de suplantacion de identidad y de practicas de moderacion en plataformas de modelos abiertos, no como una opcion tecnica para desarrollo o investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `deepseek_v3`, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se observan safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO). El unico indicio es el tag `deepseek_v3`, que en Hugging Face suele asociarse a modelos con arquitectura Mixture-of-Experts similar a DeepSeek-V3, pero no hay configuracion, pesos ni model card tecnica que lo respalde. El repositorio parece haber sido creado para suplantar la identidad de un modelo DeepSeek y ha sido posteriormente reservado por el equipo de CyberIncidents.

No se dispone de informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Cualquier afirmacion al respecto seria especulativa y no debe considerarse.

## Capacidades

- No se puede confirmar ninguna capacidad de generacion de texto, razonamiento, codigo o matematicas, al no existir pesos ni configuracion verificable.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay evidencia de modo de razonamiento (thinking mode), vision, audio ni otras capacidades especiales.
- El repositorio, tal como esta, no es ejecutable ni cargable con librerias estandar como `transformers`, `vLLM` o `llama.cpp`.

## Casos de uso

- Investigacion de incidentes de suplantacion: el repositorio sirve como evidencia para analizar como se crean nombres y namespaces que imitan modelos conocidos, y que senales permiten detectarlos (autor no oficial, cero descargas, model card con aviso de reserva).
- Formacion en seguridad de la cadena de suministro de modelos: puede usarse como ejemplo practico en talleres sobre verificacion de procedencia de artefactos en Hugging Face.
- Auditoria de pipelines de descarga automatica: util para probar reglas que rechacen repositorios sin licencia, sin pesos y con avisos de moderacion antes de integrarlos en CI/CD.
- Desarrollo de heuristicas de moderacion: permite validar clasificadores que detecten repositorios reservados por CyberIncidents y bloqueen su uso en produccion.
- Documentacion de taxonomias de riesgo: sirve para ilustrar la categoria de "repositorio senuelo" o "namespace squatting" en guias internas de gobierno de IA.
- Analisis forense de metadatos: la diferencia entre fecha de creacion y actualizacion (pocos minutos) y la ausencia de descargas son indicadores utiles para entrenar modelos de deteccion de abuso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen pesos ni evaluaciones que permitan medir MMLU, HumanEval, GSM8K ni ninguna otra metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna aplicable, ya que el repositorio no contiene artefactos ejecutables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anthfu/DeepSeek-V4-Pro | no disponible | no disponible | no disponible | repositorio reservado, sin pesos |
| DeepSeek-V3 (oficial) | 671B totales, 37B activos (MoE) | 128K | licencia propia de DeepSeek | disponible en Hugging Face |
| DeepSeek-R1 (oficial) | 671B totales, 37B activos (MoE) | 128K | licencia MIT | disponible en Hugging Face |
| Qwen2.5-72B-Instruct | 72B densos | 128K | Apache 2.0 | disponible en Hugging Face |

La comparativa se incluye solo como referencia de categoria; los datos de los modelos oficiales pueden variar y deben verificarse en sus repositorios. El repositorio analizado no es funcionalmente comparable con ninguno de ellos.

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable: no hay pesos, configuracion ni tokenizador.
- La model card indica explicitamente que el espacio de nombres fue utilizado previamente por un actor malicioso y ahora esta reservado por CyberIncidents.
- Riesgo alto de suplantacion de identidad: el nombre imita la familia DeepSeek sin ser una publicacion oficial.
- No se debe descargar ni ejecutar codigo de este repositorio en entornos de produccion sin una auditoria previa.
- Ausencia total de licencia: no hay permisos explicitos de uso, lo que impide cualquier uso comercial legitimo.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto, al no existir modelo evaluable.
- Cualquier integracion automatica que resuelva el identificador `anthfu/DeepSeek-V4-Pro` como si fuera un modelo DeepSeek oficial constituye un fallo de cadena de suministro.
- Se recomienda verificar siempre el autor oficial (por ejemplo, `deepseek-ai`) antes de descargar modelos con nombres de familias conocidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthfu/DeepSeek-V4-Pro
- Perfil de CyberIncidents: https://huggingface.co/CyberIncidents
- Organizacion oficial de DeepSeek en Hugging Face (referencia para verificar autenticidad): https://huggingface.co/deepseek-ai
