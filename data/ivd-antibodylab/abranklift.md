# IVD-AntibodyLab/abranklift

## Resumen

AbRankLift es un modelo de IA especializado en el diseño y optimización de anticuerpos, desarrollado por IVD-AntibodyLab. Concretamente, actúa como el componente de propuesta de mutaciones legales dentro del flujo de trabajo AbGROLoop, un sistema de optimización de anticuerpos basado en ranking proteico. El modelo propone sustituciones de aminoácidos restringidas por guardas de CDR (regiones determinantes de complementariedad) y bioquímicas, y cada propuesta solo se retiene si la comparación completa del flujo de trabajo mediante ACRRank muestra una mejora estricta.

El repositorio contiene una única red de política para inferencia, `AbGROLoop_AbRankLift_policy.pt`, junto con su configuración de red congelada y su política de mutación. No incluye ejemplos de entrenamiento, estado del optimizador, rutas locales ni pesos base de terceros. La arquitectura y el número de parámetros no se detallan en la información disponible.

La relevancia de este modelo radica en su papel como componente de un sistema más amplio de ingeniería de anticuerpos asistida por IA. La licencia AbGROLoop Use-Only 1.0 restringe el uso a versiones sin modificar y prohíbe la modificación y redistribución, lo que condiciona su aplicabilidad en entornos de producción o investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red de política para inferencia (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | abgroloop-use-only-1.0 |
| Formato de pesos | .pt (PyTorch) |

## Arquitectura y entrenamiento

La información disponible indica que AbRankLift es una red de política (*policy network*) de solo inferencia. Propone sustituciones de aminoácidos bajo guardas bloqueadas de CDR y bioquímicas, y utiliza numeración ANARCII/AbNumber directamente en el entorno de ejecución público, sin aplicar parches específicos de máquina. No se proporcionan detalles sobre el tipo de arquitectura (transformer, redes densas, etc.), el número de capas, el presupuesto de entrenamiento ni los datos utilizados.

Respecto al entrenamiento, no se documentan el número de tokens, la composición del conjunto de datos ni si se emplearon técnicas como RLHF o DPO. La model card aclara que las puntuaciones de la política son señales sustitutivas (*surrogate signals*) y no constituyen medidas de afinidad, desarrollabilidad, seguridad, eficacia o evidencia clínica. Cada propuesta de mutación se valida externamente mediante la comparación ACRRank del flujo de trabajo completo, y solo se reemplaza al progenitor si existe una mejora estricta. Los candidatos sin descendencia que mejore permanecen en el conjunto de supervivientes.

## Capacidades

- Propuesta de mutaciones legales de aminoácidos bajo guardas de CDR y bioquímicas.
- Generación de sustituciones para progenitores seleccionados dentro del flujo AbGROLoop.
- Puntuación de candidatos como señal sustitutiva para el ranking ACRRank.
- Integración con numeración ANARCII/AbNumber para el direccionamiento de residuos.
- No impone límite final de candidatos; informa de todos los supervivientes y sus rankings.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: propuesta de mutaciones en el dominio de anticuerpos (CDR).

## Casos de uso

- Optimización de anticuerpos candidatos: AbRankLift propone sustituciones de aminoácidos sobre progenitores seleccionados, y el flujo ACRRank filtra las propuestas que no mejoran, lo que permite iterar sobre librerías de anticuerpos con criterio cuantitativo.
- Ingeniería de CDR: al operar bajo guardas de CDR bloqueadas, el modelo es adecuado para explorar mutaciones dentro de las regiones determinantes de complementariedad sin alterar el marco estructural.
- Filtrado de mutaciones bioquímicamente viables: las guardas bioquímicas reducen propuestas no deseables, lo que disminuye el número de candidatos a validar experimentalmente.
- Integración en pipelines de descubrimiento de fármacos: el modelo puede actuar como componente de propuesta dentro de una tubería mayor que combine ranking, validación in silico y selección de candidatos.
- Priorización de supervivientes: al reportar todos los supervivientes con sus rankings en lugar de aplicar un corte top-K, facilita la revisión humana de candidatos en estudios de desarrollo de anticuerpos.
- Investigación en diseño computacional de proteínas: sirve como referencia para experimentos sobre políticas de mutación y su interacción con funciones de ranking externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni tamaño de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante PyTorch con el archivo `AbGROLoop_AbRankLift_policy.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Las puntuaciones de la política son señales sustitutivas y no representan afinidad medida, desarrollabilidad, seguridad, eficacia ni evidencia clínica.
- Las propuestas de mutación solo son válidas dentro del flujo AbGROLoop completo; usarlas de forma aislada carece de garantías.
- La licencia abgroloop-use-only-1.0 permite el uso sin modificar, pero prohíbe la modificación y la redistribución, lo que limita su uso comercial y su integración en productos derivados.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque el dominio de aplicación (diseño de anticuerpos) exige validación experimental.
- No se especifican idiomas soportados ni longitud de contexto.
- Se recomienda conservar la revisión del bloqueo de modelo (*model-lock*) junto con los resultados reportados.
- El repositorio no contiene datos de entrenamiento ni pesos base de terceros, lo que impide reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/IVD-AntibodyLab/abranklift
- Licencia (GitHub): https://github.com/IVD-AntibodyLab/AbGROLoop/blob/main/LICENSE
