# Junbos/PsiSynergy

## Resumen

PsiSynergy es un modelo de prediccion de sinergia y antagonismo entre pares de farmacos en cepas bacterianas, desarrollado por el usuario Junbos en el marco del proyecto ml4bio. Su proposito es asistir en el descubrimiento de combinaciones de farmacos eficaces contra patogenos clinicos multirresistentes, un problema de salud publica creciente donde la resistencia a antimicrobianos reduce las opciones terapeuticas disponibles.

El modelo combina representaciones de farmacos obtenidas con KPGT (embeddings moleculares) y representaciones genomicas de la cepa bacteriana obtenidas con Evo (tokens de secuencia), fusionadas mediante un transformer simetrico con atencion cruzada. La simetria se garantiza construyendo la representacion del par a partir de la suma, la diferencia absoluta y el producto elemento a elemento de ambos embeddings, de modo que intercambiar el orden de los farmacos produce la misma prediccion.

El repositorio incluye pesos de inferencia, caracteristicas precomputadas para 79 farmacos y seis cepas, y cinco checkpoints de validacion cruzada. Es un modelo de investigacion pequeno (0.4 GB de repositorio) orientado a un benchmark concreto derivado del estudio de Brochado et al. (Nature, 2018), no un modelo de lenguaje generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer simetrico con atencion cruzada sobre tokens genomicos Evo y clasificador sobre k-mers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre conjuntos fijos de tokens de farmaco y genoma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PsiSynergy es un transformer simetrico disenado especificamente para pares de farmacos. Un encoder compartido proyecta los dos embeddings KPGT de los farmacos a una representacion conjunta construida a partir de su suma, su diferencia absoluta y su producto elemento a elemento; esta construccion garantiza invariancia al orden del par. Dicha representacion consulta los tokens genomicos de la cepa (generados con Evo) mediante atencion cruzada, y un clasificador final combina el resultado con conteos de k-mers codificados para emitir la prediccion de sinergia o antagonismo.

El entrenamiento se realizo sobre el conjunto etiquetado del benchmark de Brochado et al. (Nature, 559, 259-263, 2018), con dos variantes: un checkpoint entrenado con aumento de datos por intercambio de farmacos (`model.safetensors`, usado por defecto en inferencia y en el cribado de librerias de compuestos) y otro sin dicho aumento (`model_noaug.safetensors`). Se proporcionan cinco checkpoints de validacion cruzada de cinco pliegues junto con las predicciones por fila. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplica en un modelo discriminativo de este tipo).

## Capacidades

- Prediccion binaria de sinergia o antagonismo para un par de farmacos en una cepa bacteriana concreta.
- Invariancia al orden del par de farmacos gracias a la construccion simetrica de la representacion.
- Integracion de informacion genomica de la cepa mediante tokens Evo y conteos de k-mers.
- Cribado de librerias de compuestos: el checkpoint por defecto se uso en el screen de libreria de compuestos descrito en el repositorio.
- Evaluacion reproducible mediante validacion cruzada de cinco pliegues con predicciones por fila incluidas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo discriminativo de dominio biologico.

## Casos de uso

- Cribado de combinaciones antibacterianas: dado un par de farmacos y una cepa clinica multirresistente, el modelo predice si la combinacion es sinergica o antagonista, permitiendo priorizar candidatos antes de ensayos experimentales.
- Descubrimiento de terapias combinadas contra patogenos multirresistentes: el modelo integra la genomica de la cepa (tokens Evo) para adaptar la prediccion a cepas concretas, algo relevante cuando la resistencia varia entre aislamientos clinicos.
- Reposicionamiento de farmacos: al disponer de embeddings KPGT para 79 farmacos, se pueden evaluar pares ya aprobados frente a cepas de interes sin necesidad de reentrenar.
- Analisis de librerias de compuestos: el checkpoint `model.safetensors` se empleo en el cribado de una libreria de compuestos, sirviendo como referencia para pipelines de seleccion a gran escala.
- Investigacion en resistencia a antimicrobianos: el modelo y sus features precomputadas permiten reproducir el benchmark de Brochado et al. y comparar nuevas arquitecturas contra una linea base publicada.
- Validacion metodologica de modelos simetricos: la comparacion entre `model.safetensors` (con aumento por intercambio) y `model_noaug.safetensors` (sin aumento) sirve para estudiar el efecto de la simetria inducida por datos en tareas de pares.
- Docencia y prototipado en bioinformatica: el repositorio incluye entorno conda, script de descarga de assets y `predict.py`, lo que facilita su uso en cursos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye predicciones y etiquetas por pliegue (`cv/folds.csv`) para la validacion cruzada de cinco pliegues, pero no se proporcionan metricas agregadas (AUC, accuracy, F1) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0.4 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; la VRAM necesaria es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o incluso CPU es viable para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, etc.).
- Opciones de despliegue: el flujo oficial es clonar el repositorio de GitHub, crear el entorno conda con `environment.yml`, descargar los assets con `setup_assets.py --cv` y ejecutar `predict.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. PsiSynergy es un modelo especifico de prediccion de sinergia farmacologica en bacterias; no se han identificado en los datos disponibles alternativas equivalentes con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre 79 farmacos y seis cepas bacterianas segun las features precomputadas; no generaliza a farmacos o cepas fuera de ese conjunto sin recalcular features con KPGT y Evo.
- Modelo de investigacion: no esta validado clinicamente ni debe usarse para decisiones terapeuticas en pacientes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o negativos en la prediccion de sinergia, con implicaciones experimentales.
- Sesgos del dataset: el benchmark deriva de Brochado et al. (2018), por lo que los sesgos de seleccion de farmacos y cepas de ese estudio se heredan.
- Licencia MIT: permisiva para uso comercial, pero el modelo no incluye garantias ni soporte; el uso comercial en contexto clinico requeriria validacion adicional.
- Dependencias externas: requiere los embeddings KPGT y los tokens Evo, que deben obtenerse mediante el script de assets del repositorio; no se distribuyen dentro del propio repo de Hugging Face.
- Sin metricas publicadas: no se han publicado resultados de benchmarks agregados en la informacion disponible, lo que dificulta evaluar su rendimiento frente a alternativas.
- Fecha de creacion en 2026 y cero descargas: el modelo es muy reciente y sin adopcion documentada, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Junbos/PsiSynergy
- Repositorio de codigo: https://github.com/ml4bio/PsiSynergy
- Referencia del benchmark: Brochado et al., *Species-specific activity of antibacterial drug combinations*, Nature 559, 259-263 (2018)
- Referencia de KPGT: Li et al., Nature Communications 14, 7568 (2023)
- Referencia de Evo: Nguyen et al., Science 386, eado9336 (2024)
