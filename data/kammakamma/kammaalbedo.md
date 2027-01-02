# kammakamma/KammaAlbedo

## Resumen
KammaAlbedo (`KAMMA-MAT-03`) es un modelo de regresión tabular desarrollado por el usuario kammakamma que estima el albedo (la proporción de luz que refleja la superficie) de asteroides a partir de datos fotométricos y orbitales. No es una red neuronal ni un transformer: el propio autor indica que emplea árboles potenciados (*boosted trees*) que devuelven un valor central junto con límites del 10 % y del 90 %.

El modelo se entrenó con 71.242 asteroides con albedo en SsODNet, en su mayoría procedentes de mediciones en infrarrojo de NEOWISE. En 4.230 asteroides reservados para prueba, el error relativo mediano es del 19 %, la correlación de rangos es de 0,82 y el 61 % de las estimaciones queda dentro del 25 % del valor medido. La entrada combina reflectancias de Gaia DR3 en longitudes de onda entre 374 y 1034 nm en pasos de 44 nm (normalizadas a 1 en 550 nm), parámetros orbitales (`a`, `e`, `i`, `H`), colores SDSS opcionales (`ug`, `gr`, `ri`, `iz`, `n_beob`) y campos derivados como `steigung` y `band1`.

Es relevante porque ofrece una estimación rápida y ejecutable en CPU del albedo de asteroides sin necesidad de nuevos datos infrarrojos, útil para estudios preliminares de poblaciones pequeñas o con cobertura incompleta de NEOWISE. La distribución de pesos y textos es CC BY 4.0 y el código es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árboles potenciados (boosted trees, regresión tabular) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible (no requiere cuantización; pesos nativos ejecutables en CPU) |
| Idiomas soportados | inglés (documentación y etiquetas); las entradas son numéricas |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | No especificado; se cargan con `huggingface_hub` y `kamma_models.load` (el autor indica que no usa ficheros pickle) |

Campos de entrada: reflectancias Gaia `r374` a `r1034` en pasos de 44 nm (valor 1 en 550 nm), `a`, `e`, `i`, `H`, opcionalmente `ug`, `gr`, `ri`, `iz`, `n_beob`, y los derivados `steigung` y `band1` si se aportan las bandas.

## Arquitectura y entrenamiento
El modelo es un regresor tabular basado en árboles potenciados. No se especifica en la model card el número de árboles, profundidad, tasa de aprendizaje ni hiperparámetros concretos. La salida no es un valor puntual: entrega una estimación central y los límites del intervalo 10 %–90 % como medida de incertidumbre.

El entrenamiento usa 71.242 asteroides con albedo registrado en SsODNet, en su mayoría derivados de observaciones infrarrojas de NEOWISE. La validación se realizó sobre 4.230 asteroides excluidos, donde se obtuvieron un error relativo mediano del 19 %, una correlación de rangos de 0,82 y una cobertura del 61 % de casos dentro del 25 % del valor medido. El autor indica que el desarrollo se hizo con ayuda de IA (Claude) y que el listado de lo excluido está en el repositorio de GitHub.

## Capacidades
- Estimación puntual del albedo superficial de un asteroide a partir de entradas astronómicas numéricas.
- Cálculo de un intervalo de incertidumbre 10 %–90 % junto con el valor central.
- Manejo de valores faltantes (los campos opcionales como colores SDSS o `n_beob` pueden omitirse).
- Generación automática de características derivadas (`steigung`, `band1`) cuando se proporcionan bandas fotométricas.
- Inferencia en CPU sin necesidad de GPU y sin ficheros pickle.
- No dispone de generación de texto, visión, tool calling, razonamiento multietapa ni capacidades de agente.

## Casos de uso
- Catalogación preliminar de poblaciones de asteroides: predecir el albedo de objetos con datos Gaia DR3 y parámetros orbitales pero sin mediciones infrarrojas de NEOWISE.
- Filtrado de candidatos en estudios de dinámica de familias de asteroides: usar el albedo estimado para distinguir asteroides típicos de silicatos (albedo alto) frente a de tipo carbonoso (albedo bajo).
- Planificación de observaciones: emplear la estimación central y el intervalo 10 %–90 % para priorizar seguimientos en telescopios terrestres o misiones de exploración.
- Análisis masivo sin GPU: ejecutar millones de estimaciones en un nodo CPU con NumPy y `huggingface_hub`.
- Completar catálogos astronómicos propios: rellenar el campo de albedo para objetos ausentes de SsODNet con una cota de incertidumbre explícita.
- Detección de anomalías: identificar asteroides cuya estimación se aleja mucho de las medidas existentes, como indicio de errores de catálogo o propiedades inusuales.
- Estudio de asteroides cercanos a la Tierra en fase exploratoria: útil únicamente como primera aproximación, dados los errores elevados en ese subconjunto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son:

| Metrica | Valor |
|---|---|
| Asteroides en entrenamiento | 71.242 |
| Asteroides en prueba | 4.230 |
| Error relativo mediano en prueba | 19 % |
| Correlación de rangos | 0,82 |
| Proporción dentro del 25 % del valor medido | 61 % |
| Cobertura del intervalo 10 %–90 % | 77 % (esperado 80 %) |
| Error mediano en asteroides cercanos a la Tierra (10 en prueba) | 48 % |

## Requisitos de hardware
- No requiere GPU: el propio autor indica que el modelo se ejecuta en CPU.
- VRAM estimada: 0 GB (no se cargan pesos en memoria de GPU).
- Dependencias de software: `numpy` y `huggingface_hub`, además del paquete `kamma_models` descargado junto con el repositorio.
- El tamaño del repositorio figura como 0,0 GB en Hugging Face, lo que es coherente con un conjunto de árboles potenciados.
- GPU recomendadas: no aplica.
- Opciones de despliegue: integración directa en scripts de Python mediante `snapshot_download` y `kamma_models.load`, o a través del repositorio de GitHub del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de la misma categoría (regresión tabular de albedo de asteroides) en la información proporcionada.

| Modelo | Tarea | Parametros | Contexto | Licencia | Distribución |
|---|---|---|---|---|---|
| KammaAlbedo (KAMMA-MAT-03) | Regresión tabular de albedo de asteroides | no disponible (árboles potenciados) | no aplica | CC BY 4.0 (pesos y textos) / MIT (código) | Hugging Face y GitHub del autor |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El intervalo 10 %–90 % declarado es demasiado estrecho: captura el 77 % de los casos en prueba, no el 80 % esperado, por lo que su uso como cota de incertidumbre subestima la dispersión real.
- Los asteroides cercanos a la Tierra tienen un error mediano del 48 %, casi el triple del error general del 19 %, y en prueba solo hay 10 objetos de este tipo; las predicciones para esa población son poco fiables.
- Los albedos infrarrojos de referencia empleados como verdad tienen errores propios que se propagan a la estimación.
- El error relativo mediano del 19 % implica que, en asteroides con albedo bajo (típicamente 0,03–0,06), las diferencias absolutas son pequeñas, pero pueden ser críticas al comparar dos objetos.
- El modelo produce etiquetas numéricas y no genera texto; no debe emplearse como componente de agentes ni para tareas fuera de la regresión tabular astronómica.
- La documentación está en inglés y las entradas son numéricas: no hay soporte multilingüe en el sentido habitual.
- La model card indica que el desarrollo se realizó con ayuda de IA (Claude); conviene revisar el código y los datos de entrenamiento antes de su uso en producción científica.
- Licencia CC BY 4.0: el uso comercial está permitido, pero exige atribución al autor. El código está bajo MIT.
- La versión es la 1.0 y el repositorio no registra descargas ni «likes» en el momento de la consulta: no existe evidencia pública de validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kammakamma/KammaAlbedo
- Repositorio de código y datos: https://github.com/KammaKamma/kamma-models
- SsODNet (IMCCE): https://ssp.imcce.fr/webservices/ssodnet/
- Referencia de SsODNet: Berthier et al. 2023 (mencionado en la model card, sin URL directa proporcionada)
- ESA Gaia DR3: Gaia Collaboration, DPAC (mencionado en la model card, sin URL directa proporcionada)
- Sloan Digital Sky Survey (mencionado en la model card, sin URL directa proporcionada)
