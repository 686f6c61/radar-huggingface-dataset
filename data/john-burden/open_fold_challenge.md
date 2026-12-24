# John-Burden/Open_Fold_Challenge

## Resumen

Open_Fold_Challenge (entrada Golden_Eagle) es el informe de metodo y los artefactos de resultados de una participacion en el OpenBind Blind Challenge 1, centrado en la prediccion de la estructura de complejos proteina-ligando del objetivo NS2B-NS3 proteasa del virus Zika. No es un modelo de lenguaje ni un modelo generativo de pesos publicados por el autor: el repositorio documenta un pipeline de co-folding y reparacion geometrica aplicado a 400 compuestos, con 400 complejos enviados y un resultado reportado del 72,5 % de exito (145/200 aciertos) en el conjunto evaluado.

El componente tecnico diferencial no es el generador de poses —un modelo de co-folding no guiado, Protenix `protenix_base_20250630_v1.0.0`, con muestreo estandar—, sino una etapa de reparacion geometrica construida en torno a cinco clases de defecto que el co-folding produce y que la puerta estandar de validez PoseBusters en configuracion `dock` no detecta. El informe documenta la prevalencia de cada defecto sobre 2000 muestras brutas (281 muestras, el 14,1 %, con al menos un defecto, repartidas en 66 de los 400 compuestos) y las reglas deterministas de reparacion o rechazo.

Es relevante ahora porque expone un fallo concreto de las metricas de validez quimica usadas habitualmente en benchmarks de docking y co-folding: una molecula puede pasar PoseBusters mientras contiene un grupo funcional con hibridacion incorrecta, como una amina bencilica primaria con angulo C-CH2-N de 178 grados y enlace C-N de 1,14 A. El repositorio tiene 0 descargas y 0 likes, y la licencia declarada es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio documenta un pipeline de co-folding, no la arquitectura de un modelo de lenguaje; el generador de poses usado es Protenix `protenix_base_20250630_v1.0.0`) |
| Parametros totales | No disponible (referidos al repositorio); el modelo de co-folding empleado no declara parametros en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto; entrada por SMILES y secuencias de proteina) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (el repositorio es una model card/informe de metodo y resultados, no se declaran archivos de pesos) |

Datos adicionales del objetivo: tres cadenas por complejo (cadena A, cofactor NS2B de 46 residuos; cadena B, dominio proteasa NS3 de 168 residuos; cadena C, ligando). La numeracion de residuos sigue la construccion y se mapea a la canonica con un desplazamiento de +43 en NS2B (Asp40 de la construccion equivale a NS2B Asp83) y +10 en NS3.

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de un metodo de ensamblaje y correccion sobre un co-folding model preexistente. La generacion de poses usa Protenix `protenix_base_20250630_v1.0.0` de forma no guiada: sin restricciones de bolsillo, sin restricciones de distancia y sin plantillas de proteina suministradas al modelo. Se generan cinco muestras por compuesto con semilla 101 para los 400 compuestos; los compuestos con muestras escasas o divergentes se re-semillan a 102 y 103, hasta 15 muestras cada uno.

Existe una pista secundaria de transferencia de plantilla, usada solo como respaldo: una biblioteca de estructuras holo publicas de NS2B-NS3 del VZV/ZIKV repartida en 136 ligandos plantilla sobre 137 estructuras y un benchmark retenido de 37. Cada consulta se empareja con el conjunto ortosterico de plantillas mediante subestructura comun maxima, se fijan los atomos emparejados, se embebe el resto con restricciones y se relaja mediante minimizacion MMFF consciente de la proteina contra el receptor rigido. La regla de ensamblaje es determinista y fijada de antemano: usar la pose de co-folding si el muestreo no guiado produce una muestra estereoquimicamente correcta y valida segun PoseBusters; si ninguna muestra no guiada es estereoquimicamente correcta, aplicar guia de quiralidad y volver a muestrear; y recurrir a la transferencia de plantilla solo si la guia tambien falla. La seleccion de la pose representativa dentro de cada compuesto es el medoide tras superposicion, calculado sobre muestras ya estereoquimicamente correctas y validas segun PoseBusters (la muestra con mas vecinos dentro de 2,0 A de RMSD corregido por simetria). No se usa la confianza del modelo como selector.

La contribucion tecnica es la etapa de reparacion de geometria, que identifica y corrige cinco clases de defecto en la geometria del ligando co-plegado, todas ellas capaces de pasar PoseBusters en configuracion `dock` (esa configuracion ejecuta `bond_lengths` y `bond_angles`, pero con tolerancias lo bastante amplias como para aceptar un enlace C-N comprimido a 1,13 A y un angulo C-CH2-N abierto a 178 grados):

| # | Defecto | Firma | Muestras afectadas | Deteccion | Reparacion |
|---|---|---|---|---|---|
| 1 | Bencilamina primaria de tipo nitrilo | C-CH2-N aprox. 178 grados, C-N aprox. 1,14 A | 59/450 (13,1 %), 16 de 90 compuestos | SMARTS `[c,C][CH2][NX3;H2]`; marcar angulo > 150 grados o C-N < 1,30 A | Reconstruir N tetraedrico a 1,47 A / 109,5 grados, azimut elegido segun el entorno proteico |
| 2 | Centro estereo invertido | Estereoisomero incorrecto de la molecula solicitada | 140/420 (33,3 %), 32 de 84 compuestos | Identidad InChI frente a la referencia | No reparable: es otro compuesto; rechazar la muestra |
| 3 | Centro estereo sp3 aplanado | Suma de los tres angulos mayores en el centro aprox. 360 grados en lugar de aprox. 333 | 56/420 (13,3 %), 14 de 84 compuestos | Capas `/t`, `/m`, `/s` de InChI; geometricamente, suma de angulos > 345 grados | Desplazar el centro aprox. 0,40 A fuera del plano de sus vecinos; solo un signo reproduce la referencia |
| 4 | Nitrilo doblado o alargado | C-C identidad N por debajo de 180 grados, C identidad N estirado hacia longitud de enlace simple | 16/55 (29,1 %), 5 de 11 compuestos | SMARTS `[#6:1][C:2]#[N:3]`; marcar angulo < 170 grados o C identidad N > 1,20 A | Colocar N en la extension lineal a 1,15 A, tras comprobar choques |
| 5 | Enlace de anillo aromatico comprimido | Enlace aromatico mucho mas corto que la geometria de referencia de la propia molecula | 10/1995 (0,5 %), 2 de 399 compuestos | Enlace aromatico mas corto por debajo del 90 % del mismo enlace en un embebido ETKDG + MMFF limpio de la misma molecula | Relajacion MMFF restringida del ligando solo, todos los atomos pesados restringidos |

La prevalencia se midio sobre las 2000 muestras brutas de co-folding que forman el pool base (cinco muestras por compuesto con una semilla, los 400 compuestos, antes de cualquier seleccion o reparacion). Cada denominador cuenta solo muestras de compuestos que contienen el grupo relevante. El informe senala que 281 de las 2000 muestras (14,1 %) acumulan al menos un defecto, repartidas en 66 de los 400 compuestos. Tambien documenta un error propio en el umbral de la clase 5: un primer detector marcaba cualquier enlace aromatico por debajo de 1,32 A en un anillo de seis miembros, calibrado sobre el benceno a 1,39 A, lo que sobrecontaba el heteroaromatico legitimo (1,31-1,34 A) e inflaba la clase unas diez veces, hasta 115 muestras y 37 compuestos frente a las 10 muestras y 2 compuestos reales.

## Capacidades

- Prediccion de estructura de complejos proteina-ligando mediante co-folding no guiado (Protenix `protenix_base_20250630_v1.0.0`) con muestreo multiple por compuesto.
- Aplicacion de restricciones de plantilla por subestructura comun maxima como via de respaldo, con fijacion de atomos emparejados, embebido con restricciones y minimizacion MMFF consciente de la proteina.
- Guia de quiralidad y re-muestreo cuando las poses no guiadas no son estereoquimicamente correctas.
- Validacion de poses mediante PoseBusters (configuracion `dock`) y verificacion de identidad estereoquimica mediante capas de InChI.
- Deteccion y reparacion automatica de cinco clases de defecto geometrico en ligandos co-plegados (bencilamina de tipo nitrilo, centro estereo invertido, centro sp3 aplanado, nitrilo doblado o alargado, enlace aromatico comprimido).
- Seleccion determinista de la pose representativa por medoide tras superposicion con RMSD corregido por simetria a 2,0 A.
- Escalabilidad: 400 compuestos procesados, hasta 15 muestras por compuesto.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Reproducibilidad de blind challenges de estructura proteina-ligando: el repositorio documenta la regla de ensamblaje fijada de antemano y el denominador de cada metrica de prevalencia, de modo que otros grupos pueden replicar las cifras sobre las 2000 muestras brutas de co-folding.
- Auditoria de puertas de validez quimica en pipelines de docking: el informe demuestra con firmas concretas (SMARTS y umbrales en angulos y distancias) que PoseBusters en configuracion `dock` acepta grupos funcionales con hibridacion incorrecta, y ofrece reglas de deteccion aplicables a cualquier pipeline.
- Investigacion sobre la proteasa NS2B-NS3 del virus Zika: el metodo se aplica al complejo de tres cadenas (NS2B de 46 residuos, NS3 de 168 residuos y ligando) y documenta el mapeo de numeracion a la canonica con desplazamientos +43 y +10.
- Despliegue de un modulo de reparacion geometrica en un flujo de co-folding existente: las cinco clases de defecto, con sus tasas de prevalencia (13,1 %, 33,3 %, 13,3 %, 29,1 % y 0,5 % sobre los denominadores correspondientes) y sus reparaciones, se pueden implementar como etapa posterior al muestreo antes de calcular metricas.
- Seleccion robusta de poses en campanas de cribado virtual: la seleccion por medoide tras superposicion evita usar la confianza del modelo como criterio, con un umbral de 2,0 A de RMSD corregido por simetria.
- Calibracion de umbrales detectores sobre geometria heteroaromatica: el caso documentado del umbral de 1,32 A en anillos de seis miembros sirve como ejemplo de falso positivo sistematico al validar detectores de enlaces aromaticos comprimidos.

## Benchmarks y rendimiento

Resultados reportados en el informe para la entrada Golden_Eagle sobre NS2B-NS3 del virus Zika (400 complejos enviados):

| Metrica | Valor |
|---|---|
| Exito | 72,5 % |
| Aciertos | 145/200 |
| PoseBusters | 200/200 |
| LDDT-PLI medio | 0,8488 |
| BiSyRMSD medio | 1,5875 A |
| LDDT-LP medio | 0,9788 |

Prevalencia de defectos geometricos sobre las 2000 muestras brutas de co-folding (5 muestras por compuesto, 1 semilla, 400 compuestos):

| Defecto | Muestras afectadas | Compuestos afectados |
|---|---|---|
| Clase 1 (bencilamina de tipo nitrilo) | 59/450 (13,1 %) | 16 de 90 |
| Clase 2 (centro estereo invertido) | 140/420 (33,3 %) | 32 de 84 |
| Clase 3 (centro sp3 aplanado) | 56/420 (13,3 %) | 14 de 84 |
| Clase 4 (nitrilo doblado o alargado) | 16/55 (29,1 %) | 5 de 11 |
| Clase 5 (enlace aromatico comprimido) | 10/1995 (0,5 %) | 2 de 399 |
| Cualquier defecto | 281/2000 (14,1 %) | 66 de 400 |

El informe no publica comparativas contra otros participantes del challenge ni curvas de rendimiento por metrica; la unica referencia comparativa interna es el benchmark retenido de 37 para transferencia de plantilla, donde se midio aproximadamente 5-9 % en la banda de cobertura MCS inferior a 0,8.

## Requisitos de hardware

- No se proporcionan requisitos de VRAM ni de GPU en la informacion disponible; el repositorio no publica pesos que cargar en local.
- El informe indica que Protenix `protenix_base_20250630_v1.0.0` se ejecuto en CPU/GPU en la nube, sin especificar el hardware concreto.
- La etapa de reparacion (deteccion por SMARTS, calculo de InChI, embebido ETKDG y minimizacion MMFF) es requisito de CPU; no se documentan tiempos ni rendimiento por muestra.
- No se indican opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, que no aplican a este artefacto.
- Coste computacional observado: hasta 15 muestras de co-folding por compuesto para 400 compuestos (2000 muestras en el pool base, cinco por compuesto a semilla 101).

## Comparativa con modelos similares

| Criterio | Open_Fold_Challenge (Golden_Eagle) | Otros participantes del OpenBind Blind Challenge 1 | Protenix `protenix_base_20250630_v1.0.0` (generador subyacente) |
|---|---|---|---|
| Tipo | Informe de metodo y resultados de un pipeline de co-folding con reparacion geometrica | No disponible en la informacion | Modelo de co-folding proteina-ligando |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No aplica | No disponible | No disponible |
| Resultado | 72,5 % de exito (145/200), PoseBusters 200/200, LDDT-PLI 0,8488 | No disponible | Usado sin guia; no se reporta su rendimiento aislado |
| Postprocesado | Reparacion de 5 clases de defecto, guia de quiralidad, transferencia de plantilla como respaldo, seleccion por medoide | No disponible | No aplica (es el propio generador) |
| Licencia | CC-BY-4.0 | No disponible | No disponible |
| Disponibilidad | Repositorio de Hugging Face con 0 descargas y 0 likes; no hay pesos publicados | No disponible | Ejecutable en la nube segun el informe |

## Limitaciones y advertencias

- El defecto de clase 2 (centro estereo invertido) no se repara: la muestra se rechaza porque corresponde a otro compuesto. Esto ocurrio en 140 de 420 muestras (33,3 %), en 32 de 84 compuestos con centro estereo.
- La transferencia de plantilla usada como respaldo se midio en aproximadamente 5-9 % de acierto en la banda de cobertura MCS inferior a 0,8, donde cae la mayor parte de la poblacion de respaldo; el autor la acepta como medida de integridad, no de precision, asumiendo una perdida de puntuacion.
- PoseBusters en configuracion `dock` no es una garantia de validez quimica: acepta enlaces C-N comprimidos a 1,13 A y angulos C-CH2-N de 178 grados. Confiar en esa puerta como criterio unico deja pasar moleculas con hibridacion incorrecta.
- Las tasas de prevalencia se midieron sobre 2000 muestras brutas de una unica semilla (101) y cinco muestras por compuesto; no se reporta varianza entre semillas.
- Los umbrales de deteccion son sensibles a la quimica: el error documentado del umbral de 1,32 A sobre anillos de seis miembros inflo la clase 5 unas diez veces, de 10 muestras y 2 compuestos a 115 muestras y 37 compuestos.
- No se realizo enumeracion de protonacion ni de tautomeros: los ligandos se tomaron directamente de los SMILES suministrados, lo que puede afectar la concordancia de poses y de identidad.
- El repositorio no publica pesos, scripts ni resultados completos por compuesto: es una model card/informe de metodo, por lo que no es directamente reejecutable sin reconstruir el pipeline.
- La licencia CC-BY-4.0 permite uso comercial y obras derivadas con atribucion; no se indican restricciones adicionales ni patentes, pero tampoco se aclara la licencia de los datos de plantilla y del conjunto de benchmark retenido.
- No hay informacion sobre idiomas, sesgos ni alucinacion en el sentido de un modelo de lenguaje: no aplica a este artefacto.
- La numeracion de residuos no es la canonica: sin aplicar los desplazamientos (+43 en NS2B, +10 en NS3) cualquier comparacion con literatura es incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/John-Burden/Open_Fold_Challenge
- Protenix (modelo de co-folding citado en el informe): no se proporciona enlace en la informacion disponible
- PoseBusters (herramienta de validacion citada): no se proporciona enlace en la informacion disponible
- OpenBind Blind Challenge 1 (informacion del challenge): no se proporciona enlace en la informacion disponible
- Resultado de busqueda adicional no relacionado con el modelo (John the Ripper): https://www.openwall.com/john/ ; no guarda relacion con este repositorio y se descarta como referencia tecnica.
