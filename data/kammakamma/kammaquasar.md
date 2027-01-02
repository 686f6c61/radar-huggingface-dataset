# kammakamma/KammaQuasar

## Resumen

KammaQuasar (`KAMMA-QSO-01`) es un modelo de clasificación tabular basado en árboles con boosting de gradiente, desarrollado por KammaKamma, que separa cuásares de estrellas y galaxias combinando datos astrométricos y fotométricos de Gaia DR3, CatWISE2020 y AllWISE. El modelo aborda un problema clásico de selección de cuásares en grandes catálogos astronómicos: distinguir fuentes extragalácticas activas del fondo de estrellas y galaxias con la mayor pureza posible a bajo coste computacional.

El autor publica dos variantes: un modelo principal que requiere datos de WISE y un segundo fichero para fuentes sin datos WISE. El entrenamiento utilizó 513.907 fuentes con espectros SDSS o DESI, reservando 97.521 por región del cielo (33.883 cuásares) como conjunto de test. En ese conjunto alcanza AUC 0,9988 y un 98,6 % de recuperación con un 1 % de falsas alarmas, aunque el rendimiento cae al 42,5 % al 1 % cuando no hay datos WISE.

Es relevante para la comunidad astronómica porque ofrece una alternativa ligera (CPU, sin ficheros pickle) a clasificadores más pesados, con documentación explícita de sus límites y de la diferencia entre la distribución del conjunto de test (35 % cuásares) y la del cielo real (menos del 1 %).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Árboles con boosting de gradiente (gradient-boosted trees) |
| Parámetros totales | No disponible (no es una red neuronal; el dato no se publica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación tabular) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Inglés (documentación); el modelo procesa variables numéricas, no texto |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | Formato propio del paquete `kamma_models` (sin pickle); tamaño del repo 0,0 GB |

## Arquitectura y entrenamiento

El modelo emplea árboles con boosting de gradiente sobre variables tabulares. Las entradas son columnas de `gaia_source` (Gaia DR3), CatWISE2020 (`cw1`, `cw1e`, `cw2`, `cw2e`) y AllWISE (`w1mpro` a `w3sigmpro`); las columnas ausentes están permitidas, lo que permite aplicar el modelo a fuentes con cobertura parcial. La inferencia se ejecuta en CPU mediante una API Python (`kamma_models.load`) que devuelve predicciones ordenadas por puntuación.

El conjunto de entrenamiento y test comprende 513.907 fuentes con espectros SDSS o DESI, con 97.521 fuentes reservadas por región del cielo (33.883 cuásares). No se detalla en la información disponible el número de árboles, la profundidad, la función de pérdida ni si hubo ajuste de hiperparámetros. El autor señala que la mejora frente a un modelo más sencillo al 0,1 % de falsas alarmas está dentro del azar (84,4 % frente a 86,0 %).

## Capacidades

- Clasificación binaria de fuentes astronómicas: cuásar frente a estrella o galaxia.
- Uso de datos astrométricos y fotométricos de Gaia DR3, CatWISE2020 y AllWISE.
- Tolerancia a columnas ausentes en la tabla de entrada.
- Variante secundaria para fuentes sin datos WISE.
- Inferencia en CPU sin dependencias pesadas (solo numpy y huggingface_hub).
- No soporta tool calling, agentes, generación de texto, visión ni razonamiento multilingüe.

## Casos de uso

- Selección de candidatos a cuásar en catálogos Gaia: aplicar el modelo a tablas `gaia_source` cruzadas con WISE para priorizar fuentes antes de observaciones espectroscópicas, aprovechando el 98,6 % de recuperación al 1 % de falsas alarmas.
- Validación cruzada de catálogos espectroscópicos: usar las predicciones como filtro independiente sobre fuentes ya observadas por SDSS o DESI para detectar discrepancias en la clasificación.
- Búsqueda de cuásares débiles: el modelo mantiene un 96 % al 1 % de falsas alarmas para fuentes más débiles que G = 20, útil para estudios de objetos tenues.
- Selección de cuásares de alto desplazamiento al rojo: alcanza un 95 % al 1 % para redshift superior a 3,2, adecuado para estudios cosmológicos de épocas tempranas.
- Clasificación en regiones sin cobertura WISE: la variante sin WISE permite filtrar fuentes donde faltan datos infrarrojos, aunque con menor rendimiento (42,5 % al 1 %).
- Procesamiento masivo en infraestructura modesta: al ejecutarse en CPU y no requerir GPU, encaja en pipelines de reducción de datos en clústeres sin aceleradores.
- Control de calidad de catálogos: usar la puntuación como ordenación para revisar manualmente las fuentes con mayor probabilidad de ser cuásar.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| AUC (conjunto de test reservado por región del cielo) | 0,9988 |
| Recuperación al 1 % de falsas alarmas | 98,6 % |
| Recuperación al 0,1 % de falsas alarmas | 86 % |
| Fuentes más débiles que G = 20, al 1 % de falsas alarmas | 96 % |
| Redshift superior a 3,2, al 1 % de falsas alarmas | 95 % |
| Sin datos WISE, al 1 % de falsas alarmas | 42,5 % |
| Comparación con modelo más sencillo al 0,1 % | 84,4 % frente a 86,0 % (dentro del azar) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; el modelo no requiere GPU.
- Cabe en cualquier máquina con CPU y memoria suficiente para cargar la tabla de entrada; el tamaño del repositorio es de 0,0 GB.
- Opciones de despliegue: paquete Python `kamma_models` cargado con `huggingface_hub.snapshot_download`; dependencias numpy y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo tabular de árboles).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor menciona un "modelo más sencillo" como referencia interna, pero no se identifica ni se detallan sus características. Por tanto, la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El conjunto de test contiene un 35 % de cuásares, mientras que en el cielo real son menos del 1 %; en producción habrá muchas más falsas alarmas por cuásar detectado.
- Los cuásares rojos polvorientos están mayoritariamente ausentes del entrenamiento, por lo que el modelo los detecta mal.
- La composición de estrellas del entrenamiento difiere de la del cielo; cerca del plano de la Vía Láctea se esperan más falsas alarmas.
- La salida ordena bien los objetos, pero no es una probabilidad calibrada; es necesario fijar un umbral sobre la propia muestra.
- La variante sin WISE reduce drásticamente el rendimiento (42,5 % al 1 % de falsas alarmas).
- La mejora frente a un modelo más sencillo al 0,1 % de falsas alarmas no es estadísticamente significativa (84,4 % frente a 86,0 %).
- Licencia CC BY 4.0 para pesos y textos, MIT para el código: permite uso comercial con atribución.
- El modelo fue desarrollado con ayuda de IA (Claude), según declara el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaQuasar
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
- Sloan Digital Sky Survey: https://www.sdss.org/
- DESI Data Release 1 (acknowledgments): https://data.desi.lbl.gov/doc/acknowledgments/
