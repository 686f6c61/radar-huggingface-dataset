# mihotel9/rfd3-dcfold-consistency

## Resumen

RFD3 DCFold Consistency es un conjunto de checkpoints experimentales de tipo "estudiante" (student) obtenidos mediante destilacion sobre el modelo profesor RFD3, orientado al diseno de proteinas y a la prediccion de interacciones proteina-proteina (PPI). El autor, mihotel9, publica tres exportaciones de inferencia correspondientes a 1.000, 2.000 y 3.000 actualizaciones de optimizador, entrenadas con la metodologia SiD (distillation) sobre la variante DCFold. No se trata de los pesos oficiales del profesor RFD3 ni de RFD4-Proteina, sino de artefactos de investigacion derivados de ellos.

El modelo resuelve el problema de generar disenos de proteinas condicionados por una especificacion (design spec) mediante un muestreador de difusion con pasos de renoise, reciclado y control de sigma. Cada checkpoint contiene unicamente el diccionario de estado `G` del estudiante y el numero de paso, sin estados de optimizador, RNG ni configuracion de entrenamiento, por lo que no permiten reanudar el entrenamiento completo.

Su relevancia actual es limitada y de caracter exploratorio: la evaluacion AF3 sobre 24 dianas con semilla 0 arroja 1/24, 0/24 y 0/24 pases estrictos para 1.000, 2.000 y 3.000 actualizaciones respectivamente, sin evidencia de ventaja consistente sobre el profesor. Es un modelo PyTorch personalizado, no un AutoModel de Transformers, con un repositorio de 58,1 GB que incluye checkpoints completos e historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo PyTorch personalizado de difusion para diseno de proteinas, derivado de RFD3) |
| Parametros totales | no disponible (697 tensores por exportacion) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; condicionado por design spec) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | no disponible (sujeto a los terminos upstream de RFD3; no se afirma licencia independiente) |
| Formato de pesos | PyTorch `.pt` (pickle), state dict `G` + `step`; checkpoints completos con optimizador en `releases/20261106/` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de difusion para diseno de proteinas derivado del profesor RFD3, con un estudiante entrenado mediante destilacion (SiD) en la variante DCFold. El estudiante se exporta como un state dict `G` de 697 tensores, acompanado del numero de paso de optimizador. El pipeline de inferencia utiliza un muestreador con parametros `--steps 48 --sampler renoise --sigma_max 160 --rho 7 --n_recycle 2`, lo que indica un esquema de difusion con renoise y reciclado de pasos.

El entrenamiento se realizo en tres fases: `student_step001000.pt` corresponde a la ejecucion "repaired-prefix Mix1000" del 2026-10-17 (r2); los checkpoints de 2.000 y 3.000 pasos corresponden a una continuacion de escalado del 2026-10-21. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, ya que el dominio es diseno de proteinas y no modelado de lenguaje. Los ficheros de exportacion excluyen el modelo auxiliar `f_psi`, estados de optimizador, RNG, datos de entrenamiento y configuracion cruda. Ademas, se publican checkpoints completos con optimizador en `releases/20261106/blitz/final.pt`, `releases/20261106/dcfold/final.pt`, `releases/20261106/mix_u2000/` y `releases/20261106/mix_u3000/`, entrenados durante 2.000 actualizaciones.

## Capacidades

- Generacion de disenos de proteinas condicionados por una especificacion (`design_spec.json`) mediante muestreo por difusion.
- Prediccion y diseno de interacciones proteina-proteina (PPI) en la variante SiD-PPI.
- Muestreo configurable con renoise, control de `sigma_max`, `rho`, numero de pasos y reciclado (`n_recycle`).
- Exportacion de state dicts compatibles con el sampler existente del repositorio de codigo.
- Inspeccion en CPU sin construccion del modelo (carga con `torch.load` y `weights_only=True`).
- Soporte de checkpoints completos con estados de optimizador y RNG para recuperacion y reproducibilidad.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Investigacion en destilacion de modelos de difusion para proteinas: comparar el estudiante SiD con el profesor RFD3 en las mismas dianas y especificaciones para medir la perdida de calidad por destilacion.
- Reproduccion de experimentos de escalado: cargar los checkpoints de 1.000, 2.000 y 3.000 pasos con el sampler documentado para replicar la curva de metricas continuas observada.
- Desarrollo de pipelines de diseno de proteinas de union (binder design): integrar el sampler en flujos internos que ya dispongan del checkpoint del profesor RFD3 como configuracion base.
- Auditoria de artefactos de investigacion: verificar checksums SHA-256 y la igualdad exacta de los 697 tensores frente al estudiante original usando `manifest.json`.
- Estudio de recuperabilidad de entrenamiento: usar los checkpoints completos de `releases/20261106/` para reanudar o analizar estados de optimizador y RNG en entornos controlados.
- Docencia y formacion en protein design: servir como ejemplo practico de exportacion de estudiantes de difusion y de evaluacion AF3 sobre 24 dianas con ProteinMPNN.
- Benchmarking de infraestructura de inferencia: medir latencia y consumo de GPU del sampler con distintos valores de `--steps` y `--n_recycle` en hardware compatible.

## Benchmarks y rendimiento

| Evaluacion | 1.000 updates | 2.000 updates | 3.000 updates |
|---|---|---|---|
| AF3 pases estrictos (24 dianas, semilla 0, 4 secuencias ProteinMPNN por backbone, MSA solo de diana, sin hotspot) | 1/24 | 0/24 | 0/24 |

Las metricas continuas mejoraron ligeramente en el checkpoint de 2.000 actualizaciones, pero la mejora no se mantuvo en 3.000. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican al dominio del modelo. La evaluacion completa con acondicionamiento por hotspot permanece incompleta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 58,1 GB e incluye checkpoints completos con optimizador; los exports `student_step*.pt` son mas pequenos pero su tamano exacto no se detalla.
- GPU recomendadas: no disponible de forma explicita; la invocacion de ejemplo requiere "a compatible GPU" y el autor verifico la exportacion en CPU, sin ejecutar inferencia GPU end-to-end para esta release.
- Cabe en GPU de consumo: no disponible; depende del tamano del modelo profesor RFD3, que debe cargarse junto al estudiante.
- Opciones de despliegue: sampler propio del repositorio `fungloeng/rfd3-dcfold-consistency` (commit `aa06da4fe99c8ff30fb84c9089d8bbe2d10662a7`), con `PYTHONPATH=sid/src`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RFD3 DCFold Consistency (este) | no disponible (697 tensores por export) | no aplica | 1/24, 0/24, 0/24 pases estrictos AF3 | no disponible (sujeto a upstream RFD3) | Hugging Face, repo de 58,1 GB |
| RFD3 (profesor) | no disponible | no aplica | Referencia de comparacion; no se publican cifras en esta informacion | terminos upstream RFD3 | Requerido por el pipeline de inferencia |
| RFD4-Proteina | no disponible | no aplica | no disponible | no disponible | Mencionado como pesos oficiales distintos |
| Otros estudiantes SiD del mismo proyecto (`releases/20261106/blitz`, `dcfold`) | no disponible | no aplica | 2.000 updates; sin claim de exito AF3 | sujeto a upstream RFD3 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas externas de diseno de proteinas (por ejemplo, ProteinMPNN, RFdiffusion u otras) mas alla de las mencionadas en la model card.

## Limitaciones y advertencias

- Artefactos de investigacion sin mejor checkpoint establecido: los tres exports son experimentales y no se declara ninguno como superior.
- Resultados de evaluacion muy debiles: 1/24, 0/24 y 0/24 pases estrictos AF3, sin ventaja consistente sobre el profesor.
- La mejora en metricas continuas a 2.000 updates no se sostiene a 3.000, lo que sugiere inestabilidad en el escalado.
- Evaluacion incompleta: falta la evaluacion completa con acondicionamiento por hotspot y no hay evidencia de actividad de union experimental.
- Los exports no permiten reanudar el entrenamiento (sin `f_psi`, optimizador, RNG ni configuracion).
- Requieren el checkpoint oficial del profesor RFD3 para configuracion y componentes auxiliares, no incluido en el repositorio.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo desde fuentes de confianza.
- Licencia no explicitada: el uso comercial queda sujeto a los terminos upstream de RFD3; la disponibilidad publica no sustituye dichos terminos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma en el sentido de LLM, ya que el dominio es diseno de proteinas.
- No se ejecuto inferencia GPU end-to-end para esta release; la verificacion fue en CPU.
- No confundir con la serie anterior `update_scaling_20261012` ni con los checkpoints historicos en `releases/20261106/legacy_runs/`.

## Enlaces

- Hugging Face: https://huggingface.co/mihotel9/rfd3-dcfold-consistency
- Repositorio de codigo: https://github.com/fungloeng/rfd3-dcfold-consistency
- Documento de recuperacion y reproducibilidad: https://github.com/fungloeng/rfd3-dcfold-consistency/blob/sid-ppi-online-20260929/sid/docs/REPRODUCIBILITY_AND_RECOVERY_CN.md
- Documento de resultados de escalado (referenciado en la model card): `sid/docs/52_scaling_rfd3_final_results_20261022_cn.md` en el repositorio de codigo
- Licencia upstream RFD3 incluida como `RFD3_UPSTREAM_LICENSE.md` en el repositorio de Hugging Face
