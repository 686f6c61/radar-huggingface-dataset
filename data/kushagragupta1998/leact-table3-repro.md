# kushagragupta1998/leact-table3-repro

## Resumen

`kushagragupta1998/leact-table3-repro` no es un modelo de lenguaje entrenado, sino un repositorio de Hugging Face que documenta un plan de reproduccion de resultados del articulo *LeAct: Learning to Reason from Expert Actions* (arXiv:2607.21856). El autor declara explicitamente un veredicto "INCONCLUSIVE": no se ejecuto ningun trabajo de computo (presupuesto de 0,00 USD), por lo que el repositorio contiene unicamente la reclamacion autenticada, las comprobaciones de linaje que pudieron hacerse sin GPU, el plan de reproduccion completo y un unico script fundamentado.

El contenido relevante es la Tabla 3 del articulo, que cruza metodo (CoT ExIt frente a LeAct) con objetivo de supervision (EPF, distribucion completa de acciones del oraculo, frente a no-EPF, accion propia del modelo) sobre Leduc 10r4s, y la Figura 3a, que compara el ranking por delta hacia delante frente al ranking aleatorio con K=1 sobre el mismo pool backward R2. El repositorio no contiene pesos, tokenizador, configuracion de arquitectura ni artefactos de inferencia, por lo que no es utilizable como modelo.

Por tanto, esta ficha documenta un artefacto de investigacion reproducible y no un modelo desplegable. Todos los campos propios de un modelo (parametros, contexto, cuantizacion, licencia) se marcan como no disponibles porque el repositorio no los proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un plan de reproduccion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos en el repositorio) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo en este repositorio. El objeto tecnico es un protocolo experimental sobre el dominio `leduc_poker` con `num_ranks=10, num_suits=4` (47.040 infosets, segun la Tabla 10, p. 25 del articulo). La receta descrita en el Apendice H.4 especifica un estudiante Qwen3-8B, SFT con FSDP en bf16, learning rate de 2e-6 a 5e-6, AdamW con coseno y 3 % de warmup, longitud maxima de secuencia 2048, generacion de 4096 tokens con T=1.0 y top-p 0.95, N=8 candidatos backward, M=4 decodificadores forward, K=2 (con K=1 agudizado para el control de la Figura 3a), 2 rondas para las celdas de la Tabla 3, seleccion de checkpoint por mejor resultado entre epocas y 3 semillas de inferencia.

El repositorio identifica dos bloqueos para una reproduccion fiel. Primero, el corpus coldstart fue generado por sub-agentes de modelos frontera (Claude Opus 4.6, Gemini 3 Flash, GPT-5.2) sobre 1.400 infosets muestreados y reetiquetados con Nash de CFR; sin acceso a esas APIs, el sustituto propuesto es CoT autogenerado con Qwen3-8B, lo que invalida los valores puntuales exactos aunque preserva los contrastes metodo x objetivo. Segundo, el pipeline LeAct no esta liberado: el repositorio fijado solo contiene codigo de juego, oraculo y evaluador, de modo que el SFT con LLaMA-Factory FSDP, la decodificacion con vLLM, el scoring de delta de politica parseada, el prompting de redaccion con pi* literal y el selector BoN consciente del oraculo son reimplementaciones y constituyen el mayor riesgo de correccion.

## Capacidades

- No aplica: el repositorio no expone un modelo con capacidades de generacion, razonamiento, codigo, vision ni audio.
- Documentacion de una reclamacion cientifica: incluye la Tabla 3 autenticada con cinco filas y los valores Single/BoN reportados.
- Verificacion de linaje sin computo: confirma que el articulo resuelve en arXiv (27 paginas), que la Tabla 3 esta en la p. 9 y que las cinco filas citadas coinciden exactamente con el articulo.
- Deteccion de una excepcion numerica en el texto del articulo: la prosa afirma que solo las celdas diagonales superan a coldstart, pero la matriz mostrada lo contradice literalmente (LeAct+no-EPF mejora ambos valores de coldstart y CoT ExIt+EPF mejora Single pero empeora BoN).
- Verificacion de linaje de codigo: `google-deepmind/open_spiel` en el commit `4956843d7375e29a4c986425c66f897d7ac15340` existe y contiene el evaluador de exploitability de arbol completo y un ejemplo ejecutable.
- Plan de reproduccion con estimaciones de coste por etapas y tiers de presupuesto (piloto de 200 USD, 600 USD, 2.500 USD).
- Script fundamentado que reutiliza la superficie de API del ejemplo de OpenSpiel.
- No soporta tool calling, agentes, multi-step reasoning, capacidades multilingues ni modos especiales, al no ser un modelo.

## Casos de uso

- Auditoria de reclamaciones cientificas: el repositorio sirve como plantilla para verificar sin computo que las tablas citadas de un articulo coinciden con el PDF y que el codigo de referencia existe en el commit indicado, antes de autorizar gasto en GPU.
- Planificacion de presupuesto de reproduccion: las estimaciones por etapa (38 H200-hora por ronda LeAct, unas 304 H200-hora para las cuatro celdas de la Tabla 3, unas 76 H200-hora para el control de la Figura 3a) permiten dimensionar un piloto de 200 USD o un panel completo de 600 USD con una sola semilla.
- Formacion de investigadores en reproducibilidad: el documento separa explicitamente lo autenticado sin computo de lo que bloquea una reproduccion fiel, un patron util para preregistrar experimentos.
- Analisis de riesgo de reimplementacion: identifica que la ausencia del pipeline LeAct convierte el SFT, la decodificacion, el scoring de delta y el selector BoN en reimplementaciones, lo que ayuda a decidir donde invertir esfuerzo de validacion.
- Diseno de sustituciones controladas: documenta el reemplazo de sub-agentes frontera por CoT autogenerado con Qwen3-8B y argumenta por que los contrastes metodo x objetivo siguen siendo validos aunque los valores absolutos no se transfieran.
- Verificacion de integridad de figuras: senala que las alturas de barra de la Figura 3a no se imprimen en el articulo y que deben producirse a partir de ejecuciones propias, evitando la invencion de valores no publicados.
- Evaluacion de dominios de teoria de juegos: el uso de `leduc_poker` con 47.040 infosets y el evaluador de exploitability de OpenSpiel sirve como banco de pruebas para metodos de aprendizaje a partir de acciones expertas.

## Benchmarks y rendimiento

El repositorio reproduce los valores reportados en la Tabla 3 del articulo (exploitability Single/BoN, menor es mejor), pero no aporta mediciones propias: no se ejecuto computo.

| Fila | Single | BoN |
|---|---|---|
| Coldstart | 1,6701 | 0,2824 |
| CoT ExIt + EPF | 1,0278 | 0,6191 |
| CoT ExIt + no-EPF | 0,4432 | 0,0599 |
| LeAct + EPF | 0,1566 | 0,0019 |
| LeAct + no-EPF | 1,0565 | 0,1940 |

No se han publicado resultados de benchmarks propios en la informacion disponible. Las alturas de barra de la Figura 3a no estan impresas en el articulo y no se han generado en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos.
- GPU recomendadas para una reproduccion: H200, segun las estimaciones del plan (38 H200-hora por ronda LeAct; aproximadamente 1.500 H200-hora para la fidelidad completa al articulo).
- Coste estimado: piloto de 200 USD (coldstart mas dos celdas diagonales mas el control de ranking K=1), 600 USD para el panel 2x2 completo a escala reducida y una semilla, 2.500 USD para acercarse al estandar de reproduccion del propio articulo (conteo completo de infosets, 2 rondas, 3 semillas).
- Componente de CPU: oraculo Nash de CFR y evaluador de best response, aproximadamente 0,5 horas de CPU mas la evaluacion BR.
- Opciones de despliegue: no aplica (vLLM aparece solo como herramienta de decodificacion dentro del pipeline descrito, no como runtime de un modelo de este repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no existen alternativas comparables de la misma categoria; los unicos elementos comparables son los brazos experimentales del propio articulo (CoT ExIt frente a LeAct, EPF frente a no-EPF, coldstart como referencia), ya recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Veredicto explicito del autor: INCONCLUSIVE, sin computo autorizado y con presupuesto de 0,00 USD; no se ejecuto ningun job, sandbox ni minuto de GPU.
- El pipeline LeAct no esta liberado; el SFT, la decodificacion, el scoring de delta y el selector BoN son reimplementaciones y concentran el mayor riesgo de correccion.
- El coldstart original depende de APIs de modelos frontera no disponibles; el sustituto con Qwen3-8B invalida los valores puntuales exactos aunque preserve los contrastes internos.
- Contradiccion entre prosa y matriz en el articulo original: la afirmacion de que solo las diagonales superan a coldstart no se sostiene literalmente con los numeros mostrados, por lo que cualquier reproduccion debe preservar ambas lecturas.
- Las alturas de barra de la Figura 3a no estan impresas; no deben inventarse valores y deben generarse a partir de ejecuciones propias.
- Licencia no disponible: no se puede asumir permiso de uso comercial sobre el contenido del repositorio.
- Ausencia total de pesos, tokenizador y configuracion: el repositorio no es desplegable ni evaluable como modelo.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en el contexto de un modelo; el riesgo relevante aqui es la fidelidad de la reimplementacion y la transferibilidad de los resultados.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/kushagragupta1998/leact-table3-repro
- Articulo: https://arxiv.org/abs/2607.21856
- Codigo de referencia de OpenSpiel (commit fijado): https://github.com/google-deepmind/open_spiel/tree/4956843d7375e29a4c986425c66f897d7ac15340
- Evaluador de exploitability: https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/open_spiel/python/algorithms/exploitability.py
- Ejemplo de exploitability con politica uniforme: https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/open_spiel/python/examples/uniform_policy_exploitability.py
- Entorno ML Intern de Hugging Face: https://hf.co/chat?mode=ml-intern
