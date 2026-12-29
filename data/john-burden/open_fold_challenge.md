# John-Burden/Open_Fold_Challenge

## Resumen

Open_Fold_Challenge (entrada Golden_Eagle) es un método presentado al OpenBind Blind Challenge 1 para predecir la estructura tridimensional de complejos proteína-ligando, en concreto sobre la proteasa NS2B-NS3 del virus Zika (400 complejos enviados). No es un modelo generativo entrenado desde cero por el autor, sino un pipeline que combina un modelo de co-folding sin guiado (Protenix `protenix_base_20250630_v1.0.0`) con una etapa posterior de reparación geométrica y una vía de respaldo basada en transferencia de plantillas cristalográficas.

Su interés radica en que documenta de forma cuantitativa cinco clases de defectos geométricos que el modelo de co-folding produce y que la puerta de validación estándar (PoseBusters en configuración `dock`) no detecta: benzilaminas primarias con geometría de nitrilo, centros estereogénicos invertidos, centros sp³ aplanados, nitrilos doblados o alargados y enlaces aromáticos comprimidos. Sobre 2000 muestras crudas de co-folding, 281 (el 14,1 %) contenían al menos un defecto, repartidas en 66 de los 400 compuestos.

En la clasificación final obtuvo el puesto 19, con un 72,5 % de éxito (290/400), PoseBusters 400/400, LDDT-PLI medio de 0,8487, BiSyRMSD medio de 1,6132 Å y LDDT-LP medio de 0,9783. La publicación se distribuye como material de método (informe y datos asociados) bajo licencia CC BY 4.0, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de predicción estructural: modelo de co-folding (Protenix `protenix_base_20250630_v1.0.0`), etapa de reparación geométrica y vía de respaldo por transferencia de plantillas cristalográficas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; los complejos tienen 3 cadenas: 46 residuos de NS2B, 168 de NS3 y el ligando) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (cc-by-4.0) |
| Formato de pesos | no disponible (el repositorio no indica formato de pesos; el contenido descrito es un informe de método con resultados y estadísticas del reto) |

## Arquitectura y entrenamiento

El pipeline parte de Protenix `protenix_base_20250630_v1.0.0`, ejecutado sin guiado (sin restricciones de bolsillo, sin restricciones de distancia y sin plantillas proteicas), con cinco muestras por compuesto a semilla 101 y re-siembras a 102 y 103 para los compuestos con muestras divergentes o escasas (hasta 15 muestras). La selección de la pose representativa se hace por medoide tras superposición, entre las muestras ya estereoquímicamente correctas y válidas según PoseBusters, con un umbral de 2,0 Å de RMSD corregido por simetría; no se empleó la confianza del modelo como criterio de selección.

La regla de ensamblado es determinista y se fijó de antemano: usar la pose de co-folding si la muestra es estereoquímicamente correcta y válida; si ninguna lo es, aplicar guía de quiralidad y remuestrear; y recurrir a transferencia de plantillas solo si la guía también falla. La vía de plantillas (136 ligandos de plantilla extraídos de 137 estructuras holo públicas de ZIKV NS2B-NS3, con un conjunto de evaluación reservado de 37) empareja por subestructura común máxima, fija los átomos emparejados, incrusta el resto con restricciones y relaja mediante minimización MMFF consciente de la proteína contra el receptor rígido.

La contribución técnica diferencial es la etapa de reparación geométrica, que corrige cinco clases de defectos que pasan PoseBusters en configuración `dock` porque sus tolerancias son demasiado amplias (por ejemplo, un enlace C-N comprimido a 1,13 Å o un ángulo C-CH2-N abierto a 178° se aceptan). Los defectos y su prevalencia, medida sobre las 2000 muestras crudas (muestras de compuestos que contienen el grupo afectado en el denominador indicado): benzilamina primaria con geometría de nitrilo, 59/450 (13,1 %) en 16 de 90 compuestos; centro estereogénico invertido, 140/420 (33,3 %) en 32 de 84 compuestos, no reparable y causa de rechazo de la muestra; centro sp³ aplanado, 56/420 (13,3 %) en 14 de 84 compuestos; nitrilo doblado o alargado, 16/55 (29,1 %) en 5 de 11 compuestos; y enlace aromático comprimido, 10/1995 (0,5 %) en 2 de 399 compuestos. Los ligandos procedieron de los SMILES suministrados, sin enumeración de protonaciones ni tautómeros.

## Capacidades

- Predicción de poses de complejos proteína-ligando (co-folding) en un complejo de tres cadenas (NS2B, NS3 y ligando).
- Selección robusta de poses mediante medoide tras superposición, con filtrado previo por corrección estereoquímica y validez PoseBusters.
- Reparación automática de geometría en ligandos: reconstrucción de aminas primarias con geometría tetraédrica, desplazamiento de centros sp³ aplanados, corrección de nitrilos doblados, relajación MMFF restringida de enlaces aromáticos comprimidos y detección de estereoisómeros invertidos por identidad InChI.
- Transferencia de plantillas por subestructura común máxima como vía de respaldo, con incrustación restringida y minimización MMFF consciente de la proteína.
- Detección de defectos mediante SMARTS, capas InChI `/t`, `/m`, `/s` y comparación geométrica con una incrustación ETKDG + MMFF de referencia.
- No se documentan capacidades de lenguaje natural, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Descubrimiento de fármacos frente al virus Zika: el pipeline genera poses de ligandos en la proteasa NS2B-NS3 y aporta métricas (LDDT-PLI 0,8487, BiSyRMSD 1,6132 Å) que permiten priorizar compuestos antes de ensayos experimentales.
- Control de calidad de tuberías de co-folding: las cinco reglas de detección se pueden incorporar como puertas de validación posteriores a PoseBusters para rechazar poses con geometría funcionalmente incorrecta que el validador estándar deja pasar.
- Evaluación comparativa de modelos de co-folding: las estadísticas de prevalencia (14,1 % de muestras con al menos un defecto; 33,3 % de centros estereogénicos invertidos en compuestos afectados) sirven como referencia cuantitativa para calibrar otros modelos.
- Reparación de poses en producción de química computacional: la etapa de reparación (reconstrucción tetraédrica de aminas, desplazamiento de centros sp³ en torno a 0,40 Å fuera del plano de vecinos, colocación lineal de nitrilos a 1,15 Å) puede aplicarse a cualquier salida de co-folding antes de calcular energías o mintar datos de entrenamiento.
- Validación de ligandos en retos abiertos: la regla de ensamblado determinista (co-folding, guía de quiralidad, plantilla) puede reutilizarse como protocolo reproducible en competiciones tipo OpenBind/CASP con envíos masivos.
- Cuantificación de falsos positivos en validadores: el hallazgo de que una regla de longitudes de enlace calibrada sobre benceno (1,39 Å frente a C-N aromático de 1,31-1,34 Å) triplicaba la detección de esta clase ilustra cómo auditar los umbrales de PoseBusters en configuración `dock`.
- Construcción de conjuntos de evaluación con plantillas retenidas: la separación entre 136 ligandos de plantilla y 37 de reserva, junto con la medición de cobertura MCS, sirve para diseñar divisiones sin fuga de información en tareas de docking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible; el informe solo reporta métricas del reto OpenBind Blind Challenge 1.

| Metrica (OpenBind Blind Challenge 1, objetivo ZIKV NS2B-NS3) | Resultado |
|---|---|
| Puesto final | 19 |
| Tasa de exito | 72,5 % (290/400) |
| PoseBusters | 400/400 |
| LDDT-PLI medio | 0,8487 |
| BiSyRMSD medio | 1,6132 Å |
| LDDT-LP medio | 0,9783 |
| Muestras crudas con al menos un defecto | 281/2000 (14,1 %), en 66 de 400 compuestos |

## Requisitos de hardware

- VRAM estimada: no disponible.
- GPU recomendadas: no disponible; el informe solo indica que la ejecución se hizo en CPU/GPU en la nube sin especificar modelo ni memoria.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay pesos ni formato de inferencia publicados; se citan Protenix, PoseBusters, ETKDG y MMFF como componentes del pipeline).
- Latencia y throughput: no disponible; el volumen de cómputo descrito es de 2000 muestras crudas (5 por compuesto, hasta 15 con re-siembra) más las poses de respaldo por plantilla.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables (otros participantes del reto, AlphaFold3, Boltz o modelos de co-folding alternativos).

## Limitaciones y advertencias

- El repositorio es un informe de método del reto, no un modelo con pesos descargables; no se indica formato de pesos ni pipeline de inferencia.
- No se enumeraron protonaciones ni tautómeros a partir de los SMILES suministrados, lo que afecta a la química de las poses producidas.
- El 33,3 % de muestras de compuestos con centro quiral (140/420) resultaron ser estereoisómeros invertidos y no son reparables: deben rechazarse, con la pérdida de compuestos que ello implica.
- La vía de respaldo por plantilla tiene una precisión limitada: el informe la cifra en aproximadamente un 5-9 % en su conjunto reservado, y la población de respaldo se sitúa en su mayoría por debajo de 0,8 de cobertura MCS.
- La puerta estándar de PoseBusters en configuración `dock` no detecta los cinco defectos descritos; depender solo de ella deja pasar geometrías con hibridación incorrecta.
- La calibración de umbrales es sensible: una regla basada en benceno (1,32 Å) sobre enlaces aromáticos en anillos de seis miembros infló la detección de la clase 5 unas diez veces.
- El objetivo es una única diana (proteasa NS2B-NS3 de Zika) con un constructo concreto; la transferencia a otras dianas no está evaluada en la información disponible.
- No hay datos de sesgo ni de rendimiento multilingüe porque no se trata de un modelo de lenguaje.
- Licencia CC BY 4.0: permite uso comercial con atribución y sin restricciones adicionales, pero no se publican pesos ni código, por lo que la reutilización práctica depende de la documentación descrita.

## Enlaces

- Hugging Face: https://huggingface.co/John-Burden/Open_Fold_Challenge
