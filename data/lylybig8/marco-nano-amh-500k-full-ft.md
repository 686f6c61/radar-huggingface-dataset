# lylybig8/Marco-Nano-amh-500k-full-ft

## Resumen

Marco-Nano-amh-500k-full-ft es un checkpoint de ajuste fino completo (full fine-tuning) publicado por el usuario lylybig8 sobre su modelo base lylybig8/Marco-Nano-Base. El repositorio se presenta como un archivo auditado de pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador, con un manifiesto (UPLOAD_MANIFEST.json) que mapea los ficheros originales. El tag de arquitectura qwen3_moe indica que se apoya en una arquitectura de mezcla de expertos de la familia Qwen3, aunque el autor no documenta detalles de configuracion en la model card.

La relevancia de este lanzamiento es limitada y de caracter experimental: la model card es puramente logistica (describe que se han preservado ficheros byte a byte y que algunos directorios de checkpoint sin pesos no deben asumirse reanudables), sin informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto. El sufijo "amh" y "500k" sugiere un ajuste orientado a un idioma concreto (posiblemente amharico) sobre 500.000 ejemplos, pero esto no se confirma en la informacion disponible.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion: sin licencia declarada, sin idiomas confirmados, sin benchmarks y con 0 descargas en el momento de la consulta. Es util unicamente para quien quiera reproducir o inspeccionar el proceso de ajuste del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (mezcla de expertos, familia Qwen3) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el tag "multilingual" y el sufijo "amh" sugieren cobertura multilingue, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | lylybig8/Marco-Nano-Base |
| Tamano del repositorio | 65,6 GB |
| Tipo de ajuste | full fine-tuning (pesos completos, no adaptadores) |
| Contenido adicional | checkpoints intermedios y estados de optimizador/entrenador |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible es el tag qwen3_moe, que situa el modelo en la familia de mezcla de expertos de Qwen3: un transformer con capas MoE en las que solo una fraccion de los expertos se activa por token. No se dispone de datos sobre el numero de capas, dimension oculta, numero de expertos, top-k de enrutamiento ni longitud de contexto, ya que la model card no incluye config.json ni detalles de diseno.

Respecto al entrenamiento, el nombre del repositorio indica un ajuste fino completo sobre el modelo base, con 500.000 ejemplos presumiblemente asociados a un idioma o tarea "amh". No se documentan el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio conserva estados de optimizador y checkpoints intermedios, lo que sugiere que el autor prioriza la trazabilidad del proceso de ajuste sobre la documentacion del resultado.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer MoE de la familia Qwen3 (capacidad inferida de la arquitectura, no verificada en la model card).
- Ajuste especifico sobre un corpus de 500.000 ejemplos, presumiblemente orientado a un idioma o dominio concreto (no confirmado).
- Soporte multilingue declarado mediante el tag "multilingual", sin lista de idiomas verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades de codigo y matematicas: no documentadas para este checkpoint.

## Casos de uso

- Investigacion sobre ajuste fino completo de modelos MoE: el repositorio incluye pesos finales, checkpoints intermedios y estados de optimizador, lo que permite estudiar la evolucion del entrenamiento y comparar el modelo base con el ajustado en igualdad de condiciones.
- Reproducibilidad de experimentos academicos: el UPLOAD_MANIFEST.json y la preservacion byte a byte de metadatos originales facilitan auditar que ficheros se usaron y en que orden, util para publicaciones que exijan trazabilidad.
- Evaluacion comparativa de tecnicas de fine-tuning: al ser un full fine-tuning sobre un base identificable, sirve como referencia frente a variantes con LoRA o adaptadores sobre el mismo modelo base.
- Analisis de degradacion o especializacion linguistica: si el sufijo "amh" corresponde a un idioma de bajos recursos, el checkpoint permite medir como un ajuste de 500.000 ejemplos afecta al rendimiento en ese idioma frente al base.
- Punto de partida para ajustes posteriores: al conservarse pesos completos en safetensors, un equipo puede continuar el entrenamiento o aplicar tecnicas de alineacion adicional (DPO, RLHF) sobre este checkpoint.
- Auditoria de artefactos del Hub: util para quienes estudian la calidad y completitud de repositorios de modelos, dado que el autor documenta explicitamente que directorios sin pesos no deben asumirse reanudables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (65,6 GB) incluye pesos finales, checkpoints intermedios y estados de optimizador, por lo que no permite inferir el tamano del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible al desconocerse el numero de parametros.
- Compatibilidad con GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: al usar safetensors y arquitectura qwen3_moe, es plausible su carga con vLLM o TGI si la configuracion es compatible, pero no se confirma en la model card. llama.cpp y Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Marco-Nano-amh-500k-full-ft | no disponible | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental sin benchmarks |
| Marco-Nano-Base | no disponible | no disponible | no disponible | Hugging Face (repo del mismo autor) | Modelo base del que deriva este ajuste |
| Familia Qwen3 MoE (referencia arquitectonica) | no disponible en esta ficha | no disponible | no disponible | Hugging Face | La model card no confirma que sea un Qwen3 oficial, solo el tag de arquitectura |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; en ausencia de licencia, los derechos quedan reservados por defecto.
- Model card puramente logistica: no describe uso previsto, datos de entrenamiento, sesgos ni evaluacion, lo que impide valorar riesgos de alucinacion o sesgo de forma fundamentada.
- Checkpoints intermedios sin pesos: el propio autor advierte que los directorios de checkpoint sin ficheros de pesos no deben asumirse reanudables.
- Rutas originales en configuraciones de adaptadores: la model card indica que algunas configs pueden retener rutas de servidor originales, lo que puede romper la carga directa.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Idiomas no confirmados: el tag "multilingual" y el sufijo "amh" son indicios, no garantias, de cobertura linguistica.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no deberia desplegarse en produccion sin una evaluacion propia.
- El recuento de parametros del Hub no esta verificado; no debe usarse para estimar VRAM ni costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-amh-500k-full-ft
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Indice completo del repositorio historico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
