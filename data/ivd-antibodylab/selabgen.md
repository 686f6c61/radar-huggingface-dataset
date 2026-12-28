# IVD-AntibodyLab/selabgen

## Resumen

SelAbGen es el componente de generación de secuencias VH/VL condicionado por antígeno del proyecto AbGROLoop, desarrollado por IVD-AntibodyLab. Se distribuye como un adaptador de inferencia (`AbGROLoop_SelAbGen_adapter.pt`) que debe ejecutarse junto con un snapshot oficial de MAGE y la implementación de ProGen2 fijados por revisión inmutable y SHA-256 en el release lock del repositorio GitHub de AbGROLoop.

No es un modelo fundacional autónomo: el repositorio solo contiene los tensores del adaptador y la configuración sin rutas necesarias para la inferencia, sin ejemplos de entrenamiento, estado del optimizador, rutas locales ni pesos base de terceros. Es relevante para equipos de descubrimiento de anticuerpos que necesiten generar candidatos computacionales de cadenas variables pesada y ligera condicionados a un antígeno dentro de un flujo de trabajo completo.

Las salidas son candidatos computacionales, no evidencia medida de afinidad, seguridad, eficacia o clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de inferencia sobre MAGE y ProGen2 (versiones fijadas por release lock de AbGROLoop) |
| Parametros totales | No disponible (solo se publica el adaptador `AbGROLoop_SelAbGen_adapter.pt`) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (generación de secuencias de proteínas; idiomas no disponibles) |
| Licencia | AbGROLoop Use-Only License 1.0 (`abgroloop-use-only-1.0`) |
| Formato de pesos | Checkpoint PyTorch (`.pt`) para el adaptador; pesos base obtenidos por separado mediante el release lock |

## Arquitectura y entrenamiento

SelAbGen se presenta como la parte de generación VH/VL condicionada por antígeno de AbGROLoop. El adaptador se apoya en un snapshot oficial de MAGE y en la implementación de ProGen2, cuyas revisiones y hashes SHA-256 por fichero están fijados en el release lock del repositorio GitHub de AbGROLoop. La model card advierte explícitamente de no sustituir el modelo base por otro de nombre parecido o por una versión más nueva.

No se proporcionan datos sobre arquitectura interna detallada, número de parámetros, tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación. El repositorio ocupa 0.1 GB e incluye únicamente los tensores del adaptador y su configuración para inferencia.

## Capacidades

- Generación de secuencias de anticuerpos VH/VL condicionadas por antígeno.
- Generación de secuencias de proteínas como tarea general del proyecto.
- Integración obligatoria dentro del flujo de trabajo completo de AbGROLoop.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (salida en alfabeto de aminoácidos).
- Capacidades especiales: no disponibles más allá de la generación condicionada por antígeno.

## Casos de uso

- Generación de candidatos de anticuerpos en descubrimiento temprano: uso del adaptador sobre MAGE y ProGen2 para producir secuencias VH/VL condicionadas a un antígeno diana dentro del pipeline AbGROLoop, antes de cribado experimental.
- Integración en flujos de trabajo de laboratorio húmedo: SelAbGen aporta candidatos computacionales que se priorizan y validan después mediante ensayos de unión; la model card señala explícitamente que las salidas no son evidencia de afinidad medida.
- Reproducibilidad en estudios internos: fijación de revisiones y hashes SHA-256 mediante el release lock de AbGROLoop permite reproducir resultados y reportar la versión exacta del modelo junto con las predicciones.
- Evaluación comparativa de adaptadores: investigadores que quieran comparar el adaptador SelAbGen con otros adaptadores de AbGROLoop sobre el mismo modelo base fijado, manteniendo constantes MAGE y ProGen2.
- Prototipado en bioinformática estructural: generación de librerías VH/VL condicionadas para análisis computacionales aguas abajo (modelado, docking o filtrado heurístico), siempre dentro del flujo de AbGROLoop.
- Uso educativo y metodológico: estudio de adaptación condicionada de modelos de proteínas sin necesidad de reentrenar el modelo base, respetando las restricciones de redistribución de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del snapshot de MAGE y de ProGen2 fijados por AbGROLoop, cuyos tamaños no se indican.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el código de AbGROLoop liberado en GitHub, que carga el adaptador `AbGROLoop_SelAbGen_adapter.pt` junto con MAGE y ProGen2 fijados; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables para esta ficha; no disponible.

## Limitaciones y advertencias

- No es un modelo fundacional autónomo: requiere MAGE y ProGen2 en las revisiones exactas del release lock de AbGROLoop; sustituir el base por otra versión invalida los resultados.
- Las salidas son candidatos computacionales, no medidas de afinidad, seguridad, eficacia ni evidencia clínica.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible en términos de tasa; la model card limita el uso a inferencia dentro del flujo AbGROLoop.
- Limitaciones de idioma: no aplica; la salida es de secuencias de aminoácidos.
- Licencia `abgroloop-use-only-1.0`: permite uso sin modificación; prohíbe modificación y redistribución. Revisar el fichero LICENSE del repositorio antes de uso comercial o derivado.
- El repositorio no incluye ejemplos de entrenamiento ni estado del optimizador, por lo que no es posible reentrenarlo a partir de estos artefactos.
- El tamaño del repo (0.1 GB) indica que solo contiene el adaptador y su configuración; los pesos base deben obtenerse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/IVD-AntibodyLab/selabgen
- Repositorio AbGROLoop: https://github.com/IVD-AntibodyLab/AbGROLoop
- Licencia AbGROLoop Use-Only 1.0: https://github.com/IVD-AntibodyLab/AbGROLoop/blob/main/LICENSE
